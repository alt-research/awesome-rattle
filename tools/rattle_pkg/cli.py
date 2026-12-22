"""Command line front end for the local catalog."""
import argparse
import json
import sys
from importlib.metadata import PackageNotFoundError, version

from .catalog import Catalog, bazel, metadata
from .workflow import create, locate, execute
from .project import Project, install_skill


def parser():
    options = argparse.ArgumentParser(add_help=False, argument_default=argparse.SUPPRESS)
    options.add_argument("--json", action="store_true", help="emit structured output")
    options.add_argument("--project", metavar="DIR", help="select an exact project root")
    p = argparse.ArgumentParser(
        prog="rattle-pkg",
        usage="%(prog)s [options] COMMAND [args]",
        description="Find Rattle packages and pin their Bazel dependencies.",
        epilog=(
            "Start here:\n"
            "  rattle-pkg search checksum\n"
            "  rattle-pkg info adler2\n"
            "  rattle-pkg plan adler2"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        parents=[options],
    )
    try:
        release = version("rattle-pkg")
    except PackageNotFoundError:
        release = "(source checkout)"
    p.add_argument("--version", action="version", version=f"%(prog)s {release}")
    commands = p.add_subparsers(dest="command", metavar="COMMAND", required=True)

    def add_command(name, help):
        return commands.add_parser(name, help=help, parents=[options])

    search = add_command("search", help="search descriptions, names, proof labels and categories")
    search.add_argument("query", nargs="*", help="all terms must match")
    search.add_argument("--kind", choices=["library", "tool", "skill", "all"], default="all")
    info = add_command("info", help="show a library's metadata and evidence link")
    info.add_argument("name")
    skill = add_command("skill", help="show the pinned skill or install it in a chosen directory")
    skill.add_argument("name")
    skill.add_argument("--locked", action="store_true", help="use the project's revision and digest")
    skill.add_argument("--install", metavar="DIR", help="fetch, verify and write a new skill folder")
    new = add_command("new", help="create a buildable Rattle package in a fresh directory")
    new.add_argument("path")
    new.add_argument("--name", help="crate name, defaults to the directory name")
    new.add_argument("--rattle", metavar="PATH", help="compiler module path relative to the new package")
    kind = new.add_mutually_exclusive_group()
    kind.add_argument("--lib", dest="kind", action="store_const", const="lib")
    kind.add_argument("--bin", dest="kind", action="store_const", const="bin")
    new.set_defaults(kind="bin")
    add_command("locate-project", help="print the path to the project manifest")
    meta = add_command("metadata", help="emit project and locked dependency metadata as JSON")
    meta.add_argument("--format-version", type=int, default=1, choices=[1])
    for action in ("build", "run"):
        cmd = add_command(action, help=f"verify managed files and invoke bazel {action}")
        cmd.add_argument("--locked", action="store_true", help="also require a current Bazel lock")
        cmd.add_argument("target", nargs="?", help="local Bazel target, e.g. //example:example")
    init = add_command("init", help="initialize a new or existing Rattle project")
    init.add_argument("--rattle", metavar="PATH", help="path to the compiler module for new projects")
    for name, desc in [("plan", "preview Bazel declarations without writing"),
                       ("add", "pin new dependencies"), ("remove", "drop dependencies"),
                       ("update", "refresh selected or all pins from this catalog")]:
        cmd = add_command(name, help=desc)
        cmd.add_argument("names", nargs="*" if name == "update" else "+")
        if name != "plan":
            cmd.add_argument("--dry-run", action="store_true", help="preview changes without writing")
    add_command("outdated", help="compare project pins to this catalog")
    add_command("list", help="list locked dependencies")
    add_command("check", help="check local file consistency without writing")
    sync = add_command("sync", help="apply manifest edits and regenerate Bazel declarations")
    sync.add_argument("--dry-run", action="store_true", help="preview changes without writing")
    add_command("mcp", help="start the read-only stdio MCP server")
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
    args.json = getattr(args, "json", False)
    args.project = getattr(args, "project", None)
    if passthrough and args.command != "run":
        cli.error("program arguments require run")
    try:
        if args.command in ("build", "run"):
            if args.json:
                raise ValueError("Build and run stream Bazel output, omit --json")
            project = Project(Catalog(), locate(args.project))
            return execute(project, args.command, args.target, args.locked, passthrough)
        if args.command == "mcp":
            try:
                from .server import serve
            except ImportError as error:
                raise ValueError("MCP needs the mcp extra. See the Tools README for the install command.") from error
            serve()
        else:
            data, text = run(args)
            print(json.dumps(data, indent=2, sort_keys=True) if args.json else text)
    except (OSError, ValueError) as error:
        print(f"rattle-pkg: {error}", file=sys.stderr)
        return 1
    return 0
