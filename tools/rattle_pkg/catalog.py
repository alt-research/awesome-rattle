"""The README owns descriptions and classifications. Pins are separately curated."""
import json
from pathlib import Path
import re
import sys

TOOLS = Path(__file__).resolve().parent.parent
if getattr(sys, "frozen", False):
    TOOLS = Path(sys._MEIPASS) / "tools"
PIN = re.compile(r"[0-9a-f]{40}")
PACKAGE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*")
MODULE = re.compile(r"[a-z][a-z0-9_]*")
TARGET = re.compile(r"//[a-zA-Z0-9_]+:[a-zA-Z0-9_]+")
ROW = re.compile(r"\| \[([^]]+)\]\((https://github\.com/[\w.-]+/([\w.-]+))\) \| ([🟢🟠🔴⚪])(?:&nbsp;| )([^|]+) \| (.+) \|")
LEGEND = re.compile(r"- ([🟢🟠🔴⚪]) \*\*([\w-]+)\*\* — ([^\\]+)\\")
DETAILS = re.compile(r" <!-- site-details: .*? -->$")
LINK = re.compile(r"- \[([^]]+)\]\((https://[^)]+)\) — (.+)")
DESCRIPTION_URL = re.compile(r"https?://[^\s)]+", re.IGNORECASE)


def validate_pin(record):
    if not isinstance(record, dict) or set(record) != {"url", "module", "target", "revision", "skill_sha256"}:
        raise ValueError("Expected a source, module, target, revision and skill digest")
    if not isinstance(record["url"], str) or not re.fullmatch(r"https://github\.com/[\w-]+/[\w.-]+", record["url"]):
        raise ValueError("Invalid package source")
    for field, pattern in (("module", MODULE), ("target", TARGET), ("revision", PIN),
                           ("skill_sha256", re.compile(r"[0-9a-f]{64}"))):
        if not isinstance(record.get(field), str) or not pattern.fullmatch(record[field]):
            raise ValueError(f"Invalid {field} in package metadata")


def key(name):
    return name.lower().replace("_", "-").removesuffix("-rattle")


class Catalog:
    def __init__(self, root=TOOLS, *, snapshot=None):
        self.revision = None
        if snapshot is None:
            readme = (root.parent / "README.md").read_text(encoding="utf-8")
            pins = json.loads((root / "packages.json").read_text(encoding="utf-8"))
        else:
            if not isinstance(snapshot, dict) or set(snapshot) != {"revision", "readme", "packages"}:
                raise ValueError("Invalid catalog snapshot")
            self.revision = snapshot["revision"]
            readme = snapshot["readme"]
            if not isinstance(self.revision, str) or not PIN.fullmatch(self.revision):
                raise ValueError("Invalid catalog revision")
            if not isinstance(readme, str) or not isinstance(snapshot["packages"], dict) or not snapshot["packages"]:
                raise ValueError("Expected catalog text and a nonempty package index")
            pins = snapshot["packages"].copy()
        if not isinstance(pins, dict):
            raise ValueError("Expected a package index object")
        self.libraries = {}
        self.items = []
        labels = {}
        section = category = ""
        for line in readme.splitlines():
            if line.startswith("## "):
                section = line[3:]
            if line.startswith("### "):
                category = line[4:]
            if section == "Proof coverage" and (legend := LEGEND.fullmatch(line)):
                icon, short, label = legend.groups()
                labels[short] = (icon, label)
            if section == "Tools" and (match := LINK.fullmatch(line)):
                name, url, description = match.groups()
                self.items.append(dict(kind="tool", name=name, url=url, description=description))
            if section != "Libraries" or not line.startswith("| ["):
                continue
            match = ROW.fullmatch(line)
            if not match:
                raise ValueError(f"Malformed library row {line}")
            name, url, repo, icon, proof, description = match.groups()
            if labels:
                if proof not in labels or labels[proof][0] != icon:
                    raise ValueError(f"Unknown proof label for {name}")
                proof = labels[proof][1]
            description = DETAILS.sub("", description)
            item = dict(kind="library", name=name, url=url, proof=proof, category=category,
                        description=description, installable=repo in pins)
            if repo in pins:
                pin = pins.pop(repo)
                validate_pin(pin)
                if not PACKAGE.fullmatch(repo) or name != repo or pin.get("url") != url:
                    raise ValueError(f"Invalid repository identifier {name}")
                item.update(pin)
                item["label"] = "@" + pin["module"] + pin["target"]
                tree = f"{url}/blob/{pin['revision']}"
                item["skill"] = f"{tree}/skills/{repo}/SKILL.md"
                item["evidence"] = f"{tree}/SOUNDNESS.md"
            if key(name) in self.libraries:
                raise ValueError(f"Duplicate package {name}")
            self.libraries[key(name)] = item
            self.items.append(item)
        if pins or not self.libraries:
            raise ValueError(f"Check README and package index consistency {list(pins)}")
        if snapshot is not None and not labels:
            raise ValueError("Missing proof legend in the downloaded catalog")

    def search(self, query="", kind="all"):
        entries = [
            entry for entry in self.items
            if kind == "all" or entry["kind"] == kind or (kind == "skill" and "skill" in entry)
        ]
        terms = query.casefold().replace("_", "-").split()
        if not terms:
            return entries

        phrase = " ".join(terms)
        matches = []
        for entry in entries:
            name = entry["name"].casefold().replace("_", "-")
            description = DESCRIPTION_URL.sub("", entry["description"]).casefold().replace("_", "-")
            labels = (entry.get("category", "") + " " + entry.get("proof", "")).casefold()
            if not all(term in name or term in description or term in labels for term in terms):
                continue

            # Prefer exact package names (including the short form), then name
            # matches and descriptions. Stable ties keep the catalog's order.
            rank = (
                phrase in (name, key(name)),
                name.startswith(phrase),
                sum(term in name for term in terms),
                sum(term in description for term in terms),
            )
            matches.append((rank, entry))
        matches.sort(key=lambda match: match[0], reverse=True)
        return [entry for _, entry in matches]

    def get(self, name, install=False):
        item = self.libraries.get(key(name))
        if not item:
            raise ValueError(f"Unknown library {name}")
        if install and not item["installable"]:
            raise ValueError(f"{name} is catalog-only. See {item['url']}")
        return item

    def plan(self, names):
        entries = [self.get(name, install=True) for name in names]
        return {item["name"]: {k: item[k] for k in
                ("url", "module", "target", "revision", "skill_sha256")}
                for item in sorted(entries, key=lambda item: item["name"])}


def bazel(packages):
    lines = ["# Generated by rattle-pkg. Commit this file with rattle.lock.json."]
    seen = {"rattle"}
    for name, item in sorted(packages.items()):
        validate_pin(item)
        module = item["module"]
        if module in seen:
            raise ValueError(f"Duplicate module {module}")
        seen.add(module)
        lines.extend(["", f"# @{module}{item['target']}", f'bazel_dep(name = "{module}")',
                      "git_override(", f'    module_name = "{module}",',
                      f'    remote = "{item["url"]}.git",', f'    commit = "{item["revision"]}",', ")"])
    return "\n".join(lines) + "\n"


def metadata(catalog, packages):
    """Use actual pins for all links. Catalog labels only describe matching records."""
    bazel(packages)
    rows = []
    for name, pin in sorted(packages.items()):
        item = catalog.get(name, install=True)
        current = catalog.plan([name])[name] == pin
        tree = f"{pin['url']}/blob/{pin['revision']}"
        rows.append(dict(name=name, **pin, label=f"@{pin['module']}{pin['target']}",
                         evidence=f"{tree}/SOUNDNESS.md", skill=f"{tree}/skills/{name}/SKILL.md",
                         matches_catalog=current, proof=item["proof"] if current else None))
    return dict(format_version=1, packages=rows)
