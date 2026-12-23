"""Exercise the installed CLI from a project, including historical pins."""
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

TOOLS = Path(__file__).resolve().parents[1]


class Workflow(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.root = self.base / "first-demo"
        self.call("new", self.root, cwd=self.base)

    def call(self, *args, cwd=None, code=0, env=None, launcher="fang"):
        result = subprocess.run([sys.executable, TOOLS / launcher, *args],
                                capture_output=True, text=True, cwd=cwd or self.root,
                                timeout=15, env=dict(env or os.environ, XDG_CACHE_HOME=str(self.base / "cache")))
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result.stderr if code else result.stdout

    def snapshot(self):
        return {p.name: (p.stat().st_mtime_ns, p.read_bytes()) for p in self.root.iterdir() if p.is_file()}

    def test_first_run_help(self):
        help_text = self.call()
        self.assertEqual(help_text, self.call("--help"))
        self.assertIn("fang search http", help_text)
        self.assertIn("fang --json plan adler2", help_text)
        self.assertIn("usage: fang search ", self.call("search", "--help"))
        self.assertIn("fang add NAME", self.call("install", "--help"))
        self.assertIn("invalid choice", self.call("unknown-command", code=2))

    def test_legacy_command_shares_project(self):
        self.assertIn("usage: rattle-pkg ", self.call("--help", launcher="rattle-pkg"))
        self.call("add", "adler2", launcher="rattle-pkg")
        before = self.snapshot()
        self.assertEqual(self.call("--json", "metadata"), self.call("--json", "metadata", launcher="rattle-pkg"))
        self.call("check")
        self.call("check", launcher="rattle-pkg")
        self.assertEqual(self.snapshot(), before)

    def test_new_templates(self):
        self.assertIn("rattle_binary(", (self.root / "BUILD.bazel").read_text())
        self.assertIn("ensures", (self.root / "src/main.rt").read_text())
        lib = self.base / "another"
        self.call("new", lib, "--lib", "--name", "my-lib", "--rattle", "../compiler")
        self.assertIn('name = "my_lib"', (lib / "BUILD.bazel").read_text())
        self.assertIn("../compiler", (lib / "MODULE.bazel").read_text())
        self.assertTrue((lib / "src/lib.rt").is_file())
        self.assertTrue((lib / "proofs/Lib.antt").is_file())
        self.assertIn("runnable target", self.call("run", cwd=lib, code=1))

    def test_configured_toolchain(self):
        home = self.base / "compiler"
        env = dict(os.environ, RATTLE_HOME=str(home))
        demo = self.base / "demo"
        self.assertIn("RATTLE_HOME", self.call("new", demo, env=env, code=1))
        self.assertFalse(demo.exists())
        (home / "bazel").mkdir(parents=True)
        (home / "bazel/rules.bzl").touch()
        self.call("new", demo, env=env)
        self.assertIn(str(home), (demo / "MODULE.bazel").read_text())
        other = self.base / "another"
        self.call("new", other, "--rattle", "../other", env=env)
        self.assertIn("../other", (other / "MODULE.bazel").read_text())

    def test_new_refuses_collisions_and_bad_input(self):
        before = self.snapshot()
        self.call("new", self.root, code=1)
        self.assertEqual(before, self.snapshot())
        for extra in [("--name", "../unsafe"), ("--name", "rattle"), ("--rattle", '"bad')]:
            path = self.base / "unused"
            self.call("new", path, *extra, code=1)
            self.assertFalse(path.exists())

    def test_discovery_and_explicit_root(self):
        below = self.root / "src"
        result = json.loads(self.call("--json", "locate-project", cwd=below))
        self.assertEqual(result["root"], str(self.root / "rattle.json"))
        self.call("add", "adler2", cwd=below)
        self.assertIn("@adler2_rattle//adler2:adler2", (self.root / "rattle_deps.bzl").read_text())
        self.call("--project", ".", "locate-project", cwd=below, code=1)
        for marker in (".git", "MODULE.bazel"):
            (below / marker).touch()
            self.call("remove", "adler2", cwd=below, code=1)
            self.assertIn("adler2", self.call("--project", "..", "check", cwd=below))
            (below / marker).unlink()

    def test_previews_match_writes(self):
        for cmd, names in [("add", ["adler2", "url"]), ("remove", ["url"]), ("update", []), ("sync", [])]:
            if cmd == "sync":
                (self.root / "rattle.json").write_text((self.root / "rattle.json").read_text().replace("adler2", "url"))
            before = self.snapshot()
            preview = json.loads(self.call("--json", cmd, *names, "--dry-run"))
            self.assertEqual(before, self.snapshot())
            actual = json.loads(self.call("--json", cmd, *names))
            for name, change in preview["changes"].items():
                self.assertEqual(change["after"], actual.get(name))
            written = [k for k, v in self.snapshot().items() if before.get(k) != v]
            self.assertEqual(sorted(written), preview["files"])
        self.assertIn("url_rattle", (self.root / "rattle_deps.bzl").read_text())

    def test_metadata_and_selective_update(self):
        self.call("add", "url", "adler2")
        lock = self.root / "rattle.lock.json"
        pins = json.loads(lock.read_text())
        for pin in pins["packages"].values():
            pin["revision"] = "d" * 40
        lock.write_text(json.dumps(pins))
        self.call("sync")
        before = self.snapshot()
        data = json.loads(self.call("metadata", "--format-version", "1"))
        self.assertEqual(data["format_version"], 1)
        self.assertEqual(data["package"], {"name": "first_demo", "kind": "bin"})
        for row in data["packages"]:
            self.assertFalse(row["matches_catalog"])
            self.assertIsNone(row["proof"])
            self.assertIn("d" * 40, row["skill"])
            self.assertIn("d" * 40, row["evidence"])
        preview = json.loads(self.call("--json", "update", "url", "--dry-run"))
        self.assertEqual(list(preview["changes"]), ["url-rattle"])
        self.assertEqual(self.snapshot(), before)
        self.call("update", "url")
        adler, url = json.loads(self.call("metadata"))["packages"]
        self.assertIsNone(adler["proof"])
        self.assertTrue(url["matches_catalog"])
        self.assertTrue(url["proof"])
        self.assertEqual(url["revision"], preview["changes"]["url-rattle"]["after"]["revision"])
        self.call("metadata", "--format-version", "2", code=2)

    def test_legacy_project_stays_manual(self):
        legacy = self.base / "legacy"
        self.call("--project", legacy, "init")
        build = legacy / "BUILD.bazel"
        build.write_text("# user build")
        labels = legacy / "rattle_deps.bzl"
        labels.write_text("# unrelated")
        self.call("add", "url", cwd=legacy)
        self.assertEqual(labels.read_text(), "# unrelated")
        self.assertEqual(build.read_text(), "# user build")
        self.assertEqual(json.loads((legacy / "rattle.json").read_text()), {"dependencies": ["url-rattle"]})

    def test_refuse_unmanaged_or_symlinked_labels(self):
        labels = self.root / "rattle_deps.bzl"
        labels.write_text("# unrelated")
        before = self.snapshot()
        self.call("sync", code=1)
        self.assertEqual(self.snapshot(), before)
        labels.unlink()
        labels.symlink_to(self.root / "other")
        self.call("sync", code=1)
        self.assertFalse((self.root / "other").exists())

    def test_invalid_manifest(self):
        for bad in ['{"dependencies":[],"dependencies":["url"]}', '{"package":null,"dependencies":[]}',
                    '{"dependencies":["url",1]}', '{"dependencies":[],"extra":true}']:
            (self.root / "rattle.json").write_text(bad)
            before = self.snapshot()
            self.call("sync", code=1)
            self.assertEqual(self.snapshot(), before)

    def test_build_run_and_failure_propagation(self):
        stub = self.base / "bazel"
        stub.write_text('#!/bin/sh\npwd > called\nprintf "%s\\n" "$@" >> called\nexit "$RESULT"\n')
        stub.chmod(0o755)
        env = dict(os.environ, PATH=str(self.base), RESULT="0")
        called = self.root / "called"
        self.call("build", "--locked", code=1, env=env)
        self.call("run", "//:demo.dev", code=1, env=env)
        self.assertFalse(called.exists())
        (self.root / "MODULE.bazel.lock").write_text("{}")
        self.call("run", "--locked", "--", "--flag", "a b", ";echo", cwd=self.root / "src", env=env)
        self.assertEqual(called.read_text().splitlines(),
                         [str(self.root), "run", "--lockfile_mode=error", "//:first_demo", "--", "--flag", "a b", ";echo"])
        self.call("build", "//...", env=dict(env, RESULT="17"), code=17)
        self.assertEqual(called.read_text().splitlines(), [str(self.root), "build", "//..."])
        called.unlink()
        (self.root / "rattle_deps.bzl").unlink()
        self.call("build", code=1, env=env)
        self.assertFalse(called.exists())

    def test_package_identity_cannot_silently_change(self):
        manifest = self.root / "rattle.json"
        for pkg in [None, {"name": "changed", "kind": "bin"}, {"name": "first_demo", "kind": "lib"}]:
            payload = {"dependencies": []}
            if pkg:
                payload["package"] = pkg
            manifest.write_text(json.dumps(payload))
            before = self.snapshot()
            self.call("sync", code=1)
            self.call("check", code=1)
            self.call("add", "url", code=1)
            self.assertEqual(self.snapshot(), before)

    def test_crate_name_conflict(self):
        for name in ("url", "url_rattle"):
            path = self.base / name
            self.call("new", path)
            self.assertIn("conflicts", self.call("add", "url", cwd=path, code=1))
            self.assertEqual(json.loads(self.call("--json", "list", cwd=path)), {})
