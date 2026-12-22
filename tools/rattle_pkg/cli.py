"""Command line front end for the local catalog."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

from .catalog import bazel, metadata
from .install import install
from .workflow import create, locate, execute
from .project import Project, install_skill
from .refresh import active_catalog, manage_catalog


def parser():
    p = argparse.ArgumentParser(
        prog="rattle-pkg",
        usage="%(prog)s [options] COMMAND [args]",
        description=(
            "Find Rattle libraries and pin them in a Bazel project.\n\n"
            "Try the catalog from any directory\n"
            "  rattle-pkg search http\n"
            "  rattle-pkg info adler2\n"
            "  rattle-pkg --json plan adler2"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="Run rattle-pkg COMMAND --help for command options.",
    )
    p.add_argument("--json", action="store_true", help="emit JSON (place before COMMAND)")
    p.add_argument("--project", metavar="DIR", help="select the project root (place before COMMAND)")
    if getattr(sys, "frozen", False):
        p.epilog += "\nUse rattle-pkg --licenses to show bundled license notices."
    commands = p.add_subparsers(prog=p.prog, dest="command", title="commands", metavar="COMMAND", required=True)
    catalog = commands.add_parser("catalog", help="refresh or inspect the local catalog")
    actions = catalog.add_subparsers(dest="action", required=True)
    actions.add_parser("refresh", help="download catalog data from Awesome Rattle master")
    actions.add_parser("status", help="show the active catalog and package counts offline")
    actions.add_parser("reset", help="return to the catalog shipped with this CLI")
    search = commands.add_parser(
        "search", help="find libraries, tools and skills",
        description="Match all terms across names, descriptions, categories and proof labels.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples\n"
            "  rattle-pkg search http headers\n"
            "  rattle-pkg search --kind tool\n"
            "  rattle-pkg --json search --kind skill checksum"
        ),
    )
    search.add_argument("query", nargs="*", metavar="TERM", help="omit to browse the whole catalog")
    search.add_argument("--kind", choices=["library", "tool", "skill", "all"], default="all",
                        help="limit results by kind (default: all)")
    info = commands.add_parser("info", help="show a library's metadata and evidence link")
    info.add_argument("name")
    skill = commands.add_parser("skill", help="show the pinned skill or install it in a chosen directory")
    skill.add_argument("name")
    skill.add_argument("--locked", action="store_true", help="use the project's revision and digest")
    skill.add_argument("--install", metavar="DIR", help="fetch, verify and write a new skill folder")
    new = commands.add_parser("new", help="create a buildable Rattle package in a fresh directory")
    new.add_argument("path")
    new.add_argument("--name", help="crate name, defaults to the directory name")
    new.add_argument("--rattle", metavar="PATH", help="compiler module path relative to the new package")
    kind = new.add_mutually_exclusive_group()
    kind.add_argument("--lib", dest="kind", action="store_const", const="lib")
    kind.add_argument("--bin", dest="kind", action="store_const", const="bin")
    new.set_defaults(kind="bin")
    commands.add_parser("locate-project", help="print the path to the project manifest")
    meta = commands.add_parser("metadata", help="emit project and locked dependency metadata as JSON")
    meta.add_argument("--format-version", type=int, default=1, choices=[1])
    for action in ("build", "run", "install"):
        desc = "build and install a local Rattle binary" if action == "install" else f"verify managed files and invoke bazel {action}"
        cmd = commands.add_parser(action, help=desc, allow_abbrev=False)
        cmd.add_argument("--locked", action="store_true", help="also require a current Bazel lock")
        cmd.add_argument("target", nargs="?", help="local Bazel target, e.g. //example:example")
        if action == "install":
            cmd.description = "Build a local Rattle program and copy it into your bin directory."
            cmd.epilog = "To add a library to your project, use rattle-pkg add NAME."
            cmd.add_argument("--bin-dir", metavar="DIR", help="destination directory (default RATTLE_BIN or ~/.local/bin)")
            cmd.add_argument("--force", action="store_true", help="replace an existing regular file")
            cmd.add_argument("--dry-run", action="store_true", help="preview without running Bazel or writing files")
    init = commands.add_parser("init", help="initialize a new or existing Rattle project")
    init.add_argument("--rattle", metavar="PATH", help="path to the compiler module for new projects")
    for name, desc in [("plan", "preview Bazel declarations without writing"),
                       ("add", "pin new dependencies"), ("remove", "drop dependencies"),
                       ("update", "refresh selected or all pins from this catalog")]:
        cmd = commands.add_parser(name, help=desc)
        if name == "add":
            cmd.description = "Pin libraries in the current project, preserving existing revisions."
            cmd.epilog = "Preview a dependency change with rattle-pkg add adler2 --dry-run."
        cmd.add_argument("names", nargs="*" if name == "update" else "+")
        if name != "plan":
            cmd.add_argument("--dry-run", action="store_true", help="preview changes without writing")
    commands.add_parser("outdated", help="compare project pins to this catalog")
    commands.add_parser("list", help="list locked dependencies")
    commands.add_parser("check", help="check local file consistency without writing")
    sync = commands.add_parser("sync", help="apply manifest edits and regenerate Bazel declarations")
    sync.add_argument("--dry-run", action="store_true", help="preview changes without writing")
    commands.add_parser("mcp", help="start the read-only stdio MCP server")
    return p


def run(args):
    command = args.command
    if command == "catalog":
        catalog = manage_catalog(args.action)
        libraries = len(catalog.libraries)
        pinnable = sum(item["installable"] for item in catalog.libraries.values())
        source = "cache" if catalog.revision else "bundled"
        data = dict(source=source, revision=catalog.revision, libraries=libraries, pinnable=pinnable)
        label = catalog.revision[:12] if catalog.revision else "bundled"
        return data, f"Active catalog: {label} ({libraries} libraries, {pinnable} pinnable)"
    catalog = active_catalog()
    if command == "search":
        rows = catalog.search(" ".join(args.query), args.kind)
        text = []
        for row in rows:
            tag = row.get("proof", "tool")
            if row.get("installable") is False:
                tag += ", catalog only"
            url = row["skill"] if args.kind == "skill" else row["url"]
            text.append(f"{row['name']} [{tag}]  {row['description']}\n  {url}")
        return rows, "\n".join(text) or "No matches"
    if command in ("info", "skill"):
        item = catalog.get(args.name, install=command == "skill")
        if command == "skill":
            item = {k: item[k] for k in ("name", "url", "revision", "skill", "skill_sha256")}
            if args.locked:
                name = item["name"]
                pins = Project(catalog, locate(args.project)).read()
                if name not in pins:
                    raise ValueError(f"Not in project {name}")
                pin = pins[name]
                item.update(revision=pin["revision"], skill_sha256=pin["skill_sha256"])
                item["skill"] = f"{pin['url']}/blob/{pin['revision']}/skills/{name}/SKILL.md"
            if args.install:
                item["installed"] = install_skill(item, args.install)
        return item, "\n".join(f"{key}: {value}" for key, value in item.items())
    if command == "plan":
        pins = catalog.plan(args.names)
        snippet = bazel(pins)
        return dict(packages=pins, bazel=snippet), snippet.rstrip()
    if command == "new":
        if args.project is not None:
            raise ValueError("Use new PATH without --project")
        project = create(catalog, args.path, args.name, args.kind, args.rattle)
        return dict(project=str(project.root), **project.package), f"Created {args.kind} package at {project.root}"
    if command == "init":
        project = Project(catalog, args.project or ".")
        project.init(args.rattle)
        return dict(project=str(project.root)), f"Initialized {project.root}"
    project = Project(catalog, locate(args.project))
    if command == "install":
        return install(project, args.target, args.locked, args.bin_dir, args.force, args.dry_run)
    if command == "locate-project":
        if not project.manifest.is_file():
            raise ValueError(f"Missing {project.manifest}")
        return dict(root=str(project.manifest)), str(project.manifest)
    if command == "metadata":
        data = metadata(catalog, project.read())
        data.update(root=str(project.root), manifest_path=str(project.manifest), package=project.package)
        return data, json.dumps(data, indent=2, sort_keys=True)
    if command == "outdated":
        old = project.read()
        latest = catalog.plan(old)
        changes = {k: dict(locked=v, catalog=latest[k]) for k, v in old.items() if v != latest[k]}
        rows = []
        for name in sorted(changes):
            fields = [field for field in old[name] if old[name][field] != latest[name][field]]
            rows.append(f"{name}  changed {', '.join(sorted(fields))}")
            for field in sorted(fields):
                rows.append(f"  {field}  {old[name][field]} -> {latest[name][field]}")
        return changes, "\n".join(rows) or "All pins match this catalog"
    if getattr(args, "dry_run", False):
        preview = project.change(command, getattr(args, "names", []), dry_run=True)
        lines = []
        for name, change in preview["changes"].items():
            before, after = change["before"], change["after"]
            if before and after:
                lines.append(f"Update {name}")
                for k in sorted(before):
                    if before[k] != after[k]:
                        lines.append(f"  {k}  {before[k]} -> {after[k]}")
            else:
                pin = after or before
                lines.append(f"{'Add' if after else 'Remove'} {name}  {pin['revision']}  @{pin['module']}{pin['target']}")
        files = ", ".join(preview["files"])
        lines.append(f"Would write {files}" if files else "No changes")
        return preview, "\n".join(lines)
    pins = project.change(command, getattr(args, "names", []))
    rows = [f"{name}  {pin['revision']}  @{pin['module']}{pin['target']}" for name, pin in pins.items()]
    return pins, f"{len(rows)} locked dependencies" + "".join("\n" + row for row in sorted(rows))


def main():
    argv = sys.argv[1:]
    if getattr(sys, "frozen", False):
        # Do not inject the bundled runtime libraries into Bazel or its children.
        if "LD_LIBRARY_PATH_ORIG" in os.environ:
            os.environ["LD_LIBRARY_PATH"] = os.environ.pop("LD_LIBRARY_PATH_ORIG")
        else:
            os.environ.pop("LD_LIBRARY_PATH", None)
        if argv == ["--licenses"]:
            sys.stdout.buffer.write((Path(sys._MEIPASS) / "NOTICES.txt").read_bytes())
            return 0
    passthrough = []
    if "--" in argv:
        sep = argv.index("--")
        first = argv[:sep]
        # Only split arguments for the run subcommand, not a search for "run".
        while first and first[0].startswith("-"):
            first = first[2:] if first[0] == "--project" else first[1:]
        if first[:1] == ["run"]:
            passthrough, argv = argv[sep + 1:], argv[:sep]
    cli = parser()
    if not argv:
        cli.print_help()
        return 0
    args = cli.parse_args(argv)
    if passthrough and args.command != "run":
        cli.error("program arguments require run")
    try:
        if args.command in ("build", "run"):
            if args.json:
                raise ValueError("Build and run stream Bazel output, omit --json")
            project = Project(active_catalog(), locate(args.project))
            return execute(project, args.command, args.target, args.locked, passthrough)
        if args.command == "mcp":
            if getattr(sys, "frozen", False):
                raise ValueError("MCP requires the Go or checkout CLI with tools/requirements-mcp.txt")
            try:
                from .server import serve
            except ImportError as error:
                raise ValueError("Install tools/requirements-mcp.txt to run the server") from error
            serve()
        else:
            data, text = run(args)
            print(json.dumps(data, indent=2, sort_keys=True) if args.json else text)
    except subprocess.CalledProcessError as error:
        print(f"rattle-pkg: build failed ({error.returncode})", file=sys.stderr)
        return error.returncode if error.returncode >= 0 else 128 - error.returncode
    except (OSError, ValueError) as error:
        print(f"rattle-pkg: {error}", file=sys.stderr)
        return 1
    return 0
