"""Refresh catalog data from one Awesome Rattle commit, independently of the CLI."""
from http.client import HTTPException
import json
import os
from pathlib import Path
from urllib.request import urlopen

from .catalog import Catalog, PIN
from .project import parse_json, read_json, write

REPOSITORY = "alt-research/awesome-rattle"
GIT_API = f"https://api.github.com/repos/{REPOSITORY}/git"
MASTER = f"{GIT_API}/ref/heads/master"
MAX_BYTES = 4 * 1024 * 1024


def cache_path():
    base = Path(os.environ.get("XDG_CACHE_HOME", ""))
    if not base.is_absolute():
        base = Path.home() / ".cache"
    # Keep the shared cache readable by existing rattle-pkg installs.
    return base / "rattle-pkg" / "catalog-v1.json"


def active_catalog():
    path = cache_path()
    try:
        snapshot = read_json(path)
        if snapshot is None:
            raise ValueError("Empty catalog snapshot")
        return Catalog(snapshot=snapshot)
    except FileNotFoundError:
        return Catalog()
    except ValueError as error:
        raise ValueError(
            f"Invalid cached catalog at {path}. Run the catalog refresh or catalog reset command"
        ) from error


def download(url):
    with urlopen(url, timeout=20) as response:
        data = response.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            raise ValueError("Catalog download exceeds the size limit")
        length = response.headers.get("Content-Length")
        if length is not None and len(data) != int(length):
            raise ValueError("Incomplete catalog download")
    return data.decode("utf-8")


def latest_revision():
    ref = parse_json(download(MASTER), "GitHub response")
    target = ref.get("object") if isinstance(ref, dict) else None
    if not isinstance(target, dict) or target.get("type") != "commit":
        raise ValueError("Expected the master branch to point to a commit")
    revision = target.get("sha")
    if not isinstance(revision, str) or not PIN.fullmatch(revision):
        raise ValueError("Invalid GitHub commit ID")
    commit = parse_json(download(f"{GIT_API}/commits/{revision}"), "GitHub commit")
    if not isinstance(commit, dict) or commit.get("sha") != revision:
        raise ValueError("GitHub returned a different catalog commit")
    verification = commit.get("verification")
    if not isinstance(verification, dict) or verification.get("verified") is not True:
        raise ValueError("The catalog commit signature has not been verified by GitHub")
    return revision


def fetch_snapshot(revision):
    base = f"https://raw.githubusercontent.com/{REPOSITORY}/{revision}"
    readme = download(f"{base}/README.md")
    packages = parse_json(download(f"{base}/tools/packages.json"), "packages.json")
    return dict(revision=revision, readme=readme, packages=packages)


def manage_catalog(action):
    if action == "status":
        return active_catalog()

    import fcntl

    # Serialize refresh and reset. Readers see one complete snapshot via atomic replace.
    path = cache_path()
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with path.with_suffix(".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if action == "reset":
            bundled = Catalog()
            path.unlink(missing_ok=True)
            return bundled
        if action != "refresh":
            raise ValueError(f"Unknown catalog action: {action}")
        try:
            revision = latest_revision()
        # Replace legacy or locally edited cache contents even when the revision matches.
            snapshot = fetch_snapshot(revision)
            catalog = Catalog(snapshot=snapshot)
        except (OSError, HTTPException, ValueError) as error:
            raise ValueError(f"Catalog refresh failed: {error}") from error
        write(path, json.dumps(snapshot, ensure_ascii=False))
        return catalog
