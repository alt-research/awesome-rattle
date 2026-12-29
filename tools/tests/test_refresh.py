"""Use an isolated cache and controlled GitHub responses for catalog updates."""
from io import BytesIO
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import call, patch

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))

from rattle_pkg import refresh
from rattle_pkg.catalog import Catalog


class TestRefresh(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        env = patch.dict(os.environ, XDG_CACHE_HOME=str(self.root / "cache"))
        env.start()
        self.addCleanup(env.stop)
        self.readme = (TOOLS.parent / "README.md").read_text(encoding="utf-8")
        self.pins = json.loads((TOOLS / "packages.json").read_text(encoding="utf-8"))
        self.pins["adler2-rattle"]["revision"] = "c" * 40
        self.ref = json.dumps({"object": {"type": "commit", "sha": "a" * 40}})
        self.verified = json.dumps({"sha": "a" * 40, "verification": {"verified": True}})

    def cli(self, *args, launcher="fang"):
        text = subprocess.check_output(
            [sys.executable, TOOLS / launcher, "--json", *args], cwd=self.root, text=True
        )
        return json.loads(text)

    def test_refresh_offline_and_reset(self):
        self.assertEqual(self.cli("catalog", "status")["source"], "bundled")
        self.assertFalse(refresh.cache_path().exists())
        self.cli("init")
        self.cli("add", "adler2")
        before = (self.root / "rattle.lock.json").read_bytes()
        files = [self.ref, self.verified, self.readme, json.dumps(self.pins)]
        with patch.object(refresh, "download", side_effect=files) as fetch:
            catalog = refresh.manage_catalog("refresh")
        base = f"https://raw.githubusercontent.com/alt-research/awesome-rattle/{'a' * 40}"
        self.assertEqual(fetch.call_args_list, [
            call(refresh.MASTER), call(f"{refresh.GIT_API}/commits/{'a' * 40}"),
            call(base + "/README.md"), call(base + "/tools/packages.json")
        ])
        self.assertEqual(self.cli("catalog", "status")["revision"], catalog.revision)
        self.assertEqual(self.cli("catalog", "status", launcher="rattle-pkg")["revision"], catalog.revision)
        self.assertEqual(self.cli("info", "adler2")["revision"], "c" * 40)
        self.assertIn("adler2-rattle", self.cli("outdated"))
        self.assertEqual((self.root / "rattle.lock.json").read_bytes(), before)
        cached = json.loads(refresh.cache_path().read_bytes())
        cached["packages"]["adler2-rattle"]["revision"] = "d" * 40
        refresh.cache_path().write_text(json.dumps(cached))
        with patch.object(refresh, "download", side_effect=files):
            refresh.manage_catalog("refresh")
        self.assertEqual(self.cli("info", "adler2")["revision"], "c" * 40)
        self.assertEqual(self.cli("catalog", "reset")["source"], "bundled")
        self.assertEqual(self.cli("info", "adler2"), Catalog().get("adler2"))
        self.assertFalse(refresh.cache_path().exists())

    def test_rejected_downloads_preserve_last_good_catalog(self):
        with patch.object(refresh, "download", side_effect=[self.ref, self.verified, self.readme, json.dumps(self.pins)]):
            refresh.manage_catalog("refresh")
        previous = refresh.cache_path().read_bytes()
        newer = self.ref.replace("a" * 40, "b" * 40)
        verified = self.verified.replace("a" * 40, "b" * 40)
        self.pins["adler2-rattle"]["url"] = "https://github.com/changed/adler2-rattle"
        for responses in ([OSError("offline")], ["{}"], [newer, self.verified],
                          [newer, verified.replace("true", "false")], [newer, "{}"],
                          [newer, verified, self.readme, TimeoutError()],
                          [newer, verified, self.readme, "{}"],
                          [newer, verified, self.readme, json.dumps(self.pins)]):
            with patch.object(refresh, "download", side_effect=responses):
                with self.assertRaisesRegex(ValueError, "Catalog refresh failed"):
                    refresh.manage_catalog("refresh")
            self.assertEqual(refresh.cache_path().read_bytes(), previous)

    def test_repair_corrupt_cache(self):
        path = refresh.cache_path()
        path.parent.mkdir(parents=True)
        for invalid in ("{", "null", "{}"):
            path.write_text(invalid)
            with self.assertRaisesRegex(ValueError, "catalog refresh"):
                refresh.active_catalog()
        with patch.object(refresh, "download", side_effect=[self.ref, self.verified, self.readme, json.dumps(self.pins)]):
            refresh.manage_catalog("refresh")
        self.assertEqual(refresh.active_catalog().revision, "a" * 40)

    def test_partial_response(self):
        response = BytesIO(b"partial")
        response.headers = {"Content-Length": "100"}
        with patch.object(refresh, "urlopen", return_value=response):
            with self.assertRaisesRegex(ValueError, "Incomplete"):
                refresh.download(refresh.MASTER)
