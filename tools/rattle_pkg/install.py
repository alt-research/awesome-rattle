"""Install a binary from the successful build's outputs, independent of bazel-bin symlinks."""
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit

from .project import expand_path
from .workflow import bazel_command


def output_uri(events, target):
    """Follow just the requested target's default output group in Bazel's event stream."""
    sets = {}
    groups = []
    kinds = []
    for line in events:
        event = json.loads(line)
        key = event["id"]
        if "namedSet" in key:
            sets[key["namedSet"]["id"]] = event["namedSetOfFiles"]
        configured = key.get("targetConfigured", {})
        if configured.get("label") == target and not configured.get("aspect"):
            kinds.append(event["configured"]["targetKind"])
        completed = key.get("targetCompleted", {})
        if completed.get("label") == target and not completed.get("aspect"):
            result = event.get("completed", {})
            if result.get("success") is True:
                groups.extend(g for g in result.get("outputGroup", []) if g["name"] == "default")
    # The Rattle macro creates a _binary rule. Reject aliases, libraries and scripts.
    if kinds != ["_binary rule"]:
        raise ValueError(f"Expected a direct Rattle binary target at {target}")
    if len(groups) != 1 or groups[0].get("incomplete"):
        raise ValueError(f"Expected a complete default output group for {target}")

    pending = [groups[0]]
    seen = set()
    files = []
    while pending:
        group = pending.pop()
        files.extend(group.get("files", group.get("inlineFiles", [])))
        for ref in group.get("fileSets", []):
            key = ref["id"]
            if key not in sets:
                raise ValueError("Missing Bazel output file set")
            if key not in seen:
                pending.append(sets[key])
                seen.add(key)

    if len(files) != 1:
        raise ValueError(f"Expected one binary from {target}")
    return files[0]["uri"]


def artifact(events, target):
    try:
        uri = urlsplit(output_uri(events, target))
    except (KeyError, TypeError, AttributeError, json.JSONDecodeError) as error:
        raise ValueError("Malformed Bazel build events") from error
    source = Path(unquote(uri.path))
    if uri.scheme != "file" or uri.netloc or not source.is_absolute() or ".." in source.parts:
        raise ValueError("Expected a locally available Bazel output")
    if source.is_symlink() or not source.is_file() or not os.access(source, os.X_OK):
        raise ValueError(f"Expected a regular executable at {source}")
    with source.open("rb") as binary:
        if binary.read(4) != b"\x7fELF":
            raise ValueError(f"Expected a Linux ELF executable from {target}")
    return source


def check_destination(dest, force):
    if dest.parent.is_symlink() or (dest.parent.exists() and not dest.parent.is_dir()):
        raise ValueError(f"Expected a directory at {dest.parent}")
    if dest.is_symlink() or (dest.exists() and not dest.is_file()):
        raise ValueError(f"Refusing to replace {dest}")
    if dest.exists() and not force:
        raise ValueError(f"{dest} exists. Use --force to replace it")


def install(project, target, locked, bin_dir, force, dry_run):
    argv = bazel_command(project, "install", target, locked)
    target = argv.pop()
    part = r"[A-Za-z0-9_][A-Za-z0-9_.+-]*"
    if not re.fullmatch(rf"//(?:{part}(?:/{part})*)?:{part}", target) or target.endswith((":all", ":all-targets")):
        raise ValueError("Specify one local binary target such as //example:example")
    if bin_dir == "":
        raise ValueError("Expected a nonempty --bin-dir")
    directory = expand_path(bin_dir or os.getenv("RATTLE_BIN") or "~/.local/bin").absolute()
    if os.pathsep in str(directory):
        raise ValueError("A bin directory cannot contain a PATH separator")
    dest = directory / target.split(":")[1]
    check_destination(dest, force)
    digest = None
    if not dry_run:
        with TemporaryDirectory() as log:
            events = Path(log) / "events.json"
            subprocess.run([*argv, "--build", "--nobuild_event_json_file_path_conversion",
                            f"--build_event_json_file={events}", target],
                           cwd=project.root, stdout=sys.stderr, check=True)
            with events.open(encoding="utf-8") as stream:
                source = artifact(stream, target)
        check_destination(dest, force)
        directory.mkdir(parents=True, exist_ok=True)
        # Same filesystem for atomic publication. A concurrent install wins over a no-force copy.
        with TemporaryDirectory(dir=directory) as staging:
            temp = Path(staging) / dest.name
            shutil.copyfile(source, temp)
            digest = hashlib.sha256()
            with temp.open("rb") as binary:
                for chunk in iter(lambda: binary.read(1024 * 1024), b""):
                    digest.update(chunk)
            digest = digest.hexdigest()
            temp.chmod(0o755)
            if force:
                temp.replace(dest)
            else:
                os.link(temp, dest)
    on_path = str(directory) in os.get_exec_path()
    text = f"{'Would build and install' if dry_run else 'Installed'} {target} to {dest}"
    if not on_path:
        text += f'\nTo use it in this shell, run export PATH={shlex.quote(str(directory))}:"$PATH"'
    return dict(target=target, path=str(dest), on_path=on_path, dry_run=dry_run, locked=locked,
                sha256=digest, proof_status="delegated_to_bazel"), text
