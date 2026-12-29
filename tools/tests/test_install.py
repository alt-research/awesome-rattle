"""Black-box installation checks with a deterministic Bazel event stream."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

CLI = Path(__file__).resolve().parents[1] / "fang"
STUB = """import json, os, sys
from pathlib import Path
args = sys.argv[1:]
Path("called").write_text(json.dumps(args))
print("build progress")
events = next(arg.split("=", 1)[1] for arg in args if arg.startswith("--build_event_json_file="))
with open(events, "w") as f:
    for row in json.loads(os.environ["EVENTS"]):
        print(json.dumps(row), file=f)
sys.exit(int(os.getenv("RESULT", 0)))
"""


class Install(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.root = self.base / "demo"
        self.bin = self.base / "tools dir"
        self.dest = self.bin / "demo"
        self.called = self.root / "called"
        stub = self.base / "bazel"
        stub.write_text(f"#!{sys.executable}\n" + STUB)
        stub.chmod(0o755)
        self.source = self.base / "build output"
        self.source.write_bytes(b"\x7fELFbinary")
        self.source.chmod(0o755)
        self.events = [
            {"id": {"namedSet": {"id": "f"}}, "namedSetOfFiles": {"files": [{"uri": self.source.as_uri()}]}},
            {"id": {"namedSet": {"id": "g"}}, "namedSetOfFiles": {"fileSets": [{"id": "f"}]}},
            {"id": {"targetConfigured": {"label": "//:demo"}}, "configured": {"targetKind": "_binary rule"}},
            {"id": {"targetCompleted": {"label": "//:demo", "aspect": "other"}}, "completed": {"success": True}},
            {"id": {"targetCompleted": {"label": "//:demo"}},
             "completed": {"success": True, "outputGroup": [{"name": "default", "fileSets": [{"id": "g"}]}]}},
        ]
        self.call("new", self.root, cwd=self.base)

    def call(self, *args, code=0, cwd=None, **overrides):
        env = dict(os.environ, PATH=str(self.base), RATTLE_BIN=str(self.bin), EVENTS=json.dumps(self.events),
                   XDG_CACHE_HOME=str(self.base / "cache"))
        env.update(overrides)
        result = subprocess.run([sys.executable, CLI, *args], env=env, cwd=cwd or self.root,
                                capture_output=True, text=True, timeout=15)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result.stderr if code else result.stdout

    def test_preview_and_install(self):
        data = json.loads(self.call("--json", "install", "--dry-run", RATTLE_BIN="", HOME=str(self.base)))
        self.assertEqual(data["path"], str(self.base / ".local/bin/demo"))
        self.assertIsNone(data["sha256"])
        self.assertEqual(data["proof_status"], "delegated_to_bazel")
        self.assertFalse((self.base / ".local").exists())
        self.assertFalse(self.called.exists())
        (self.root / "MODULE.bazel.lock").write_text("{}")
        data = json.loads(self.call("--json", "install", "--locked", cwd=self.root / "src"))
        self.assertEqual(data["path"], str(self.dest))
        self.assertEqual(data["sha256"], hashlib.sha256(self.dest.read_bytes()).hexdigest())
        self.assertEqual(data["proof_status"], "delegated_to_bazel")
        self.assertFalse(data["on_path"])
        args = json.loads(self.called.read_text())
        self.assertEqual(args[:2], ["build", "--lockfile_mode=error"])
        self.assertEqual(args[-1], "//:demo")
        self.assertFalse(self.dest.is_symlink())
        self.assertTrue(os.access(self.dest, os.X_OK))
        self.source.unlink()
        self.assertEqual(self.dest.read_bytes(), b"\x7fELFbinary")

    def test_explicit_options(self):
        self.call("install", "--f", code=2)
        self.call("install", "--bin-dir", "a:b", code=1)
        self.call("install", "--bin-dir", "~:invalid:/bin", code=1)
        self.call("new", self.base / "all", code=1)
        self.assertFalse(self.called.exists())

    def test_preflight(self):
        for target in ("//...", "//:demo.dev", "//:all", "//../foo:bar", "//:..", "//:a/b", "@repo//:demo"):
            self.call("install", target, code=1)
        self.call("install", "--locked", code=1)
        self.call("new", self.base / "libdemo", "--lib")
        self.call("install", cwd=self.base / "libdemo", code=1)
        (self.root / "rattle_deps.bzl").unlink()
        self.call("install", code=1)
        self.assertFalse(self.called.exists())
        self.assertFalse(self.bin.exists())

    def test_target_and_bin_dir(self):
        self.events[2]["id"]["targetConfigured"]["label"] = "//apps/tools:hello"
        self.events[-1]["id"]["targetCompleted"]["label"] = "//apps/tools:hello"
        text = self.call("install", "//apps/tools:hello", "--bin-dir", "out")
        self.assertIn("PATH", text)
        self.assertTrue((self.root / "out/hello").is_file())
        self.assertFalse(self.bin.exists())

    def test_replace(self):
        self.bin.mkdir()
        self.dest.write_text("old")
        self.call("install", code=1)
        self.assertFalse(self.called.exists())
        self.call("install", "--force", RESULT="17", code=17)
        self.assertEqual(self.dest.read_text(), "old")
        self.call("install", "--force")
        self.assertEqual(self.dest.read_bytes(), self.source.read_bytes())
        self.dest.unlink()
        self.dest.symlink_to(self.base / "absent")
        self.call("install", "--force", code=1)
        self.assertTrue(self.dest.is_symlink())
        self.assertFalse((self.base / "absent").exists())

    def test_invalid_artifacts(self):
        self.call("install", "//:other", code=1)
        self.source.chmod(0o644)
        self.call("install", code=1)
        self.source.chmod(0o755)
        self.source.write_text("script")
        self.call("install", code=1)
        self.events[0]["namedSetOfFiles"]["files"].append({"uri": "file:///other"})
        self.call("install", code=1)
        self.assertFalse(self.bin.exists())

    def test_reject_alias_and_bad_events(self):
        self.events[2]["configured"]["targetKind"] = "alias rule"
        self.call("install", code=1)
        self.call("install", EVENTS="[{}]", code=1)
        self.assertFalse(self.bin.exists())
