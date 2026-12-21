"""Explicit project operations. Only Bazel fetches or evaluates dependency modules."""
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
from urllib.request import urlopen

from .catalog import bazel, validate_pin

INCLUDE = 'include("//:rattle.MODULE.bazel")'
LOCK = "rattle.lock.json"
GENERATED = "rattle.MODULE.bazel"
MANIFEST = "rattle.json"


def write(path, data):
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise ValueError(f"Refusing to replace {path}")
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        tmp = Path(f.name)
        try:
            f.write(data.encode())
            f.flush()
            if path.exists():
                os.chmod(tmp, path.stat().st_mode & 0o777)
            os.replace(tmp, path)
        finally:
            tmp.unlink(missing_ok=True)


def dump(data):
    return json.dumps(data, indent=2, sort_keys=True) + "\n"


class Project:
    def __init__(self, catalog, directory):
        self.catalog = catalog
        self.root = Path(directory).resolve()
        self.module = self.root / "MODULE.bazel"
        self.lock = self.root / LOCK
        self.generated = self.root / GENERATED
        self.manifest = self.root / MANIFEST
        for p in (self.module, self.lock, self.generated, self.manifest):
            if p.is_symlink() or (p.exists() and not p.is_file()):
                raise ValueError(f"Expected a regular file at {p}")

    def init(self, path):
        for p in (self.lock, self.generated, self.manifest):
            if p.exists():
                raise ValueError(f"{p.name} already exists")
        if self.module.exists():
            text = self.module.read_text(encoding="utf-8")
            if GENERATED in text or not re.search(r'bazel_dep\(\s*name\s*=\s*["\x27]rattle["\x27]', text):
                raise ValueError("Expected a Rattle module without an existing rattle.MODULE.bazel include")
            if path:
                raise ValueError("Use the existing module's Rattle override, omit --rattle")
        else:
            path = path or "../rattle/rattle"
            if not re.fullmatch(r"[\w./ +_-]+", path):
                raise ValueError("Invalid Rattle checkout path")
            text = ('module(name = "rattle_app")\n\nbazel_dep(name = "rattle")\n'
                    f'local_path_override(module_name = "rattle", path = "{path}")\n')
        self.root.mkdir(parents=True, exist_ok=True)
        if not any((self.root / name).exists() for name in ("BUILD", "BUILD.bazel")):
            write(self.root / "BUILD.bazel", "# Root package for the module include.\n")
        self.save({})
        write(self.module, text.rstrip() + "\n\n" + INCLUDE + "\n")

    def read(self, check=True):
        if not self.module.exists() or INCLUDE not in self.module.read_text(encoding="utf-8").splitlines():
            raise ValueError("Missing module include. Run rattle-pkg init in a Rattle project")
        if not any((self.root / name).is_file() for name in ("BUILD", "BUILD.bazel")):
            raise ValueError("Root BUILD file required by the module include")
        lock = json.loads(self.lock.read_text(encoding="utf-8"))
        if not isinstance(lock, dict) or lock.get("version") != 1 or not isinstance(lock.get("packages"), dict):
            raise ValueError("Invalid lockfile")
        packages = lock["packages"]
        for name, record in packages.items():
            item = self.catalog.get(name, install=True)
            if not isinstance(record, dict) or name != item["name"] or record.get("url") != item["url"]:
                raise ValueError(f"Locked source does not match catalog for {name}")
            validate_pin(record)
        if check:
            if json.loads(self.manifest.read_text(encoding="utf-8")) != {"dependencies": sorted(packages)}:
                raise ValueError("Manifest differs from lockfile. Run sync after reviewing the manifest")
            if not self.generated.exists() or self.generated.read_text(encoding="utf-8") != bazel(packages):
                raise ValueError(f"{GENERATED} differs from lockfile. Run sync to regenerate")
        return packages

    def save(self, packages):
        generated = bazel(packages)
        write(self.manifest, dump({"dependencies": sorted(packages)}))
        write(self.lock, dump({"version": 1, "packages": packages}))
        write(self.generated, generated)

    def change(self, command, names):
        old = self.read(check=command != "sync")
        if command in ("check", "list"):
            return old
        if command == "sync":
            manifest = json.loads(self.manifest.read_text(encoding="utf-8"))
            if (not isinstance(manifest, dict) or set(manifest) != {"dependencies"} or
                    not isinstance(manifest["dependencies"], list) or
                    not all(isinstance(n, str) for n in manifest["dependencies"])):
                raise ValueError("Expected a dependencies array in rattle.json")
            names = manifest["dependencies"]
        wanted = self.catalog.plan(names)
        if command in ("remove", "update") and (unknown := set(wanted) - set(old)):
            raise ValueError(f"Not in project {sorted(unknown)}")
        if command == "remove":
            packages = {k: v for k, v in old.items() if k not in wanted}
        elif command == "update":
            packages = {**old, **(wanted or self.catalog.plan(old))}
        elif command == "sync":
            packages = {k: old.get(k, v) for k, v in wanted.items()}
        else:
            packages = {**wanted, **old}
        self.save(packages)
        return packages


def install_skill(entry, destination):
    name = entry["name"]
    slug = name.replace("_", "-")
    base = entry["url"].removeprefix("https://github.com/")
    url = f"https://raw.githubusercontent.com/{base}/{entry['revision']}/skills/{name}/SKILL.md"
    with urlopen(url, timeout=30) as response:
        data = response.read(1024 * 1024 + 1)
    if len(data) > 1024 * 1024 or hashlib.sha256(data).hexdigest() != entry["skill_sha256"]:
        raise ValueError("Skill digest mismatch")
    text = data.decode("utf-8")
    text = text.replace("](../../", f"]({entry['url']}/blob/{entry['revision']}/")
    text = text.replace(f"name: {name}\n", f"name: {slug}\n", 1)
    target = Path(destination) / slug
    target.mkdir(parents=True, exist_ok=False)
    with (target / "SKILL.md").open("x", encoding="utf-8") as f:
        f.write(text)
    return str(target / "SKILL.md")
