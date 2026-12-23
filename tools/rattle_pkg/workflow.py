"""Project discovery, scaffolding and explicit Bazel invocations."""
from pathlib import Path
import re
import subprocess

from .project import MANIFEST, LABELS, Project, package_name, write


def locate(directory=None):
    if directory is not None:
        return Path(directory).resolve()
    start = Path.cwd()
    for root in (start, *start.parents):
        manifest = root / MANIFEST
        if manifest.exists() or manifest.is_symlink():
            return root
        if any((root / f).exists() for f in ("MODULE.bazel", ".git", "WORKSPACE", "WORKSPACE.bazel")):
            break
    raise ValueError("No rattle.json found. Run the init command at the root or select --project DIR")


SOURCE = """#![targets("x86_64-linux")]

/// The sum of two bytes fits in a 16-bit result.
#[total]
pub fn sum(a: u8, b: u8) -> u16
    ensures { result ≡ a + b }
{
    a as u16 + b as u16
}
"""
MAIN = """
#[unconfined]
fn main() {
    println!("20 + 22 = {}", sum(20, 22));
}
"""
PROOFS = """from RattleGenerated.Prelude use ThisTarget
mod proofs ⦃this_target : ThisTarget⦄ where

pub from Rattle.core.specs.Lemmas.Auto use auto as default_tactic
"""


def create(catalog, directory, name, kind, rattle):
    root = Path(directory)
    name = package_name((name if name is not None else root.name).replace("-", "_"))
    if name == "all":
        raise ValueError("Choose a name other than the Bazel target pattern 'all'")
    package = dict(name=name, kind=kind)
    rule = "rattle_library" if kind == "lib" else "rattle_binary"
    source = "lib.rt" if kind == "lib" else "main.rt"
    build = f'''load("@rattle//bazel:rules.bzl", "{rule}")
load("//:{LABELS}", "RATTLE_DEPS")

{rule}(
    name = "{name}",
    deps = ["@rattle//library/std"] + RATTLE_DEPS,
    visibility = ["//visibility:public"],
)
'''
    # Check inputs before creating anything. A fresh directory never adopts existing files.
    module = Project.new_module(rattle, name)
    root.mkdir(parents=True, exist_ok=False)
    project = Project(catalog, root)
    write(project.module, module)
    write(root / "BUILD.bazel", build)
    project.init(None, package)
    (root / "src").mkdir()
    (root / "proofs").mkdir()
    write(root / "src" / source, SOURCE + (MAIN if kind == "bin" else ""))
    write(root / "proofs/Lib.antt", PROOFS)
    write(root / ".gitignore", "/bazel-*\n/user.bazelrc\n")
    write(root / ".bazelrc", "try-import %workspace%/user.bazelrc\n")
    return project


def bazel_command(project, command, target, locked):
    project.read()
    package = project.package
    if not target:
        if command in ("run", "install") and (not package or package["kind"] != "bin"):
            raise ValueError("Specify a runnable target such as //example:example")
        target = "//:" + package["name"] if package else "//..."
    if not re.fullmatch(r"//[a-zA-Z0-9_./+-]*(:[a-zA-Z0-9_.+-]+)?", target):
        raise ValueError("Expected a local Bazel target such as //example:example")
    if target.endswith(".dev"):
        raise ValueError("Choose a checked target. A .dev target gives no proof verdict")
    argv = ["bazel", "build" if command == "install" else command]
    if locked:
        if not (project.root / "MODULE.bazel.lock").is_file():
            raise ValueError("Missing MODULE.bazel.lock. Run a normal build first")
        argv.append("--lockfile_mode=error")
    return [*argv, target]


def execute(project, command, target, locked, arguments):
    argv = bazel_command(project, command, target, locked)
    if arguments:
        argv.extend(["--", *arguments])
    status = subprocess.run(argv, cwd=project.root).returncode
    return status if status >= 0 else 128 - status
