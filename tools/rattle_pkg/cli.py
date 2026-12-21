"""Command line front end for the local catalog."""
import argparse
import json
import sys

from .catalog import Catalog, bazel
from .project import Project, install_skill


def parser():
    p = argparse.ArgumentParser(prog="rattle-pkg", description="Browse and pin Awesome Rattle libraries")
    p.add_argument("--json", action="store_true", help="emit structured output")
    p.add_argument("--project", default=".", help="Bazel root (default current directory)")
    commands = p.add_subparsers(dest="command", required=True)
    search = commands.add_parser("search", help="search descriptions, names, proof labels and categories")
    search.add_argument("query", nargs="*", help="all terms must match")
    search.add_argument("--kind", choices=["library", "tool", "skill", "all"], default="all")
    info = commands.add_parser("info", help="show a library's metadata and evidence link")
    info.add_argument("name")
    skill = commands.add_parser("skill", help="show the pinned skill or install it in a chosen directory")
    skill.add_argument("name")
    skill.add_argument("--locked", action="store_true", help="use the project's revision and digest")
    skill.add_argument("--install", metavar="DIR", help="fetch, verify and write a new skill folder")
    init = commands.add_parser("init", help="initialize a new or existing Rattle project")
    init.add_argument("--rattle", metavar="PATH", help="path to the compiler module for new projects")
    for name, desc in [("plan", "preview Bazel declarations without writing"),
                       ("add", "pin new dependencies"), ("remove", "drop dependencies"),
                       ("update", "refresh selected or all pins from this catalog")]:
        commands.add_parser(name, help=desc).add_argument("names", nargs="*" if name == "update" else "+")
    commands.add_parser("outdated", help="compare project pins to this catalog")
    commands.add_parser("list", help="list locked dependencies")
    commands.add_parser("check", help="check local file consistency without writing")
    commands.add_parser("sync", help="apply manifest edits and regenerate Bazel declarations")
    commands.add_parser("mcp", help="start the read-only stdio MCP server")
    return p


def run(args):
    catalog = Catalog()
    command = args.command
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
                pins = Project(catalog, args.project).read()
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
    project = Project(catalog, args.project)
    if command == "init":
        project.init(args.rattle)
        return dict(project=str(project.root)), f"Initialized {project.root}"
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
    pins = project.change(command, getattr(args, "names", []))
    rows = [f"{name}  {pin['revision']}  @{pin['module']}{pin['target']}" for name, pin in pins.items()]
    return pins, f"{len(rows)} locked dependencies" + "".join("\n" + row for row in sorted(rows))


def main():
    args = parser().parse_args()
    try:
        if args.command == "mcp":
            try:
                from .server import serve
            except ImportError as error:
                raise ValueError("Install tools/requirements-mcp.txt to run the server") from error
            serve()
        else:
            data, text = run(args)
            print(json.dumps(data, indent=2, sort_keys=True) if args.json else text)
    except (OSError, ValueError) as error:
        print(f"rattle-pkg: {error}", file=sys.stderr)
        return 1
    return 0
