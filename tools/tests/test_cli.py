import hashlib
from io import BytesIO
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))

from rattle_pkg.catalog import Catalog, bazel
from rattle_pkg.project import Project, install_skill, INCLUDE


class TestPackages(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.catalog = Catalog()
        self.project = Project(self.catalog, self.root)

    def cli(self, *args, success=True):
        result = subprocess.run([sys.executable, str(TOOLS / "fang"), "--json", *args],
                                cwd=self.root, text=True, capture_output=True, timeout=15,
                                env=dict(os.environ, XDG_CACHE_HOME=str(self.root / "cache")))
        self.assertEqual(result.returncode, 0 if success else 1, result.stderr)
        return json.loads(result.stdout) if success else result.stderr

    def test_inventory(self):
        libs = self.cli("search", "--kind", "library")
        skills = self.cli("search", "--kind", "skill")
        self.assertEqual(len(libs), len(self.catalog.libraries))
        self.assertEqual(len(skills), sum(row["installable"] for row in libs))
        self.assertTrue(self.cli("search", "--kind", "tool", "rtly"))
        for name in ("fang", "rattle-pkg"):
            result, = self.cli("search", "--kind", "tool", name)
            self.assertEqual(result["name"], "Fang")
        self.assertTrue(self.cli("search", "adler", "checksum"))
        self.assertEqual(self.cli("info", "url_rattle")["label"], "@url_rattle//url:url")
        names = [e["name"] for e in skills]
        self.assertEqual(bazel(self.catalog.plan(names)).count("git_override("), len(skills))
        self.assertFalse(list(self.root.iterdir()))

    def test_search_relevance(self):
        rows = self.cli("search", "HTTP")
        names = [row["name"] for row in rows]
        self.assertIn("httpdate-rattle", names)
        self.assertIn("cookie-rattle", names)
        self.assertLess(names.index("httpdate-rattle"), names.index("cookie-rattle"))
        self.assertNotIn("adler2-rattle", names)
        self.assertNotIn("Maraca", names)
        self.assertEqual(self.cli("search", "serde-json")[0]["name"], "serde_json-rattle")
        self.assertEqual(self.cli("search", "url")[0]["name"], "url-rattle")
        self.assertEqual(self.cli("search", self.catalog.get("url")["revision"]), [])

    def test_search_fields_and_ties(self):
        self.catalog.items = [
            dict(name="alpha", kind="library", category="HTTP", proof="Memory safety",
                 description="Read the [guide](https://example.org/docs)."),
            dict(name="beta", kind="library", description="HTTP server"),
            dict(name="gamma", kind="library", description="HTTP client"),
            dict(name="HTTP", kind="tool", description="Client"),
        ]
        search = self.catalog.search
        self.assertEqual([row["name"] for row in search("http")], ["HTTP", "beta", "gamma", "alpha"])
        self.assertEqual(search("HTTP safety"), self.catalog.items[:1])
        self.assertEqual(search("http client", "library"), self.catalog.items[2:3])
        self.assertEqual(search("guide"), self.catalog.items[:1])
        self.assertEqual(search("example.org"), [])
        self.assertEqual(search("  "), self.catalog.items)

    def test_plan(self):
        self.assertEqual(self.cli("plan", "url", "adler2"), self.cli("plan", "adler2", "url-rattle", "url"))
        self.assertIn("Unknown library", self.cli("plan", "../file", success=False))
        self.assertFalse(list(self.root.iterdir()))

    def test_roundtrip(self):
        self.cli("init", "--rattle", "../../compiler/rattle")
        self.assertTrue((self.root / "BUILD.bazel").is_file())
        self.assertIn("../../compiler/rattle", self.project.module.read_text())
        self.cli("init", success=False)
        self.assertEqual(self.cli("check"), {})
        added = self.cli("add", "adler2", "url")
        self.assertEqual(added, self.cli("list"))
        self.cli("remove", "md-5", success=False)
        self.assertEqual(list(self.cli("remove", "url")), ["adler2-rattle"])
        self.assertEqual(self.cli("remove", "adler2"), {})

    def test_existing(self):
        original = 'bazel_dep(name = "rattle")\n# keep\n'
        self.project.module.write_text(original)
        (self.root / "BUILD").write_text("# keep")
        self.project.init(None)
        self.assertEqual(self.project.module.read_text(), original + "\n" + INCLUDE + "\n")
        self.assertFalse((self.root / "BUILD.bazel").exists())

    def test_update_is_explicit(self):
        self.project.init(None)
        first = self.project.change("add", ["url"])
        self.catalog.get("url")["revision"] = "d" * 40
        self.assertEqual(self.project.change("add", ["url"]), first)
        self.assertEqual(self.project.change("sync", []), first)
        updated = self.project.change("update", [])
        self.assertNotEqual(first, updated)
        self.assertIn("d" * 40, self.project.generated.read_text())

    def test_drift(self):
        self.project.init(None)
        self.project.manifest.write_text('{"dependencies":["adler2"]}')
        self.cli("check", success=False)
        pins = self.cli("sync")
        self.assertIn("adler2-rattle", pins)
        self.project.generated.write_text("edited")
        self.cli("check", success=False)
        self.assertEqual(self.cli("sync"), pins)
        self.assertEqual(self.cli("check"), pins)

    def test_invalid_lock(self):
        self.project.init(None)
        pins = self.project.change("add", ["url"])
        for field, value in [("module", 'a")'), ("target", "//:bad"), ("revision", "main"),
                             ("url", "https://github.com/other/url-rattle")]:
            bad = {"url-rattle": dict(pins["url-rattle"], **{field: value})}
            self.project.lock.write_text(json.dumps(dict(version=1, packages=bad)))
            with self.assertRaises(ValueError):
                self.project.change("sync", [])

    def test_symlink(self):
        self.project.lock.symlink_to(self.root / "other")
        self.cli("init", success=False)
        self.assertFalse((self.root / "other").exists())

    def test_no_partial_add(self):
        self.project.init(None)
        self.cli("add", "url", "not-in-catalog", success=False)
        self.assertEqual({}, self.cli("check"))

    def test_skill(self):
        data = b"---\nname: serde_json-rattle\n---\n[x](../../README.md)"
        entry = dict(self.catalog.get("url"), name="serde_json-rattle",
                     skill_sha256=hashlib.sha256(data).hexdigest())
        with patch("rattle_pkg.project.urlopen", side_effect=lambda *a, **kw: BytesIO(data)):
            with self.assertRaises(ValueError):
                install_skill(dict(entry, skill_sha256="0" * 64), self.root)
            self.assertFalse(list(self.root.iterdir()))
            skill = Path(install_skill(entry, self.root))
            self.assertIn("name: serde-json-rattle", skill.read_text())
            self.assertIn(entry["revision"], skill.read_text())
            with self.assertRaises(FileExistsError):
                install_skill(entry, self.root)

    def test_historical_skill(self):
        self.project.init(None)
        self.cli("skill", "url", "--locked", success=False)
        pins = self.project.change("add", ["url"])
        self.assertEqual({}, self.cli("outdated"))
        pins["url-rattle"]["revision"] = "e" * 40
        self.project.save(pins)
        self.assertIn("url-rattle", self.cli("outdated"))
        self.assertIn("e" * 40, self.cli("skill", "url", "--locked")["skill"])
        self.assertNotIn("e" * 40, self.cli("skill", "url")["skill"])

    def test_short_proof_label(self):
        index = self.root / "tools"
        index.mkdir()
        (index / "packages.json").write_text("{}")
        readme = self.root / "README.md"
        header = "## Proof coverage\n- 🟢 **Core** — Core behavior proved\\\n## Libraries\n"
        row = "| [sample](https://github.com/a/sample) | 🟢&nbsp;Core | Text. <!-- site-details: More. --> |\n"
        readme.write_text(header + row)
        item = Catalog(index).get("sample")
        self.assertEqual(item["proof"], "Core behavior proved")
        self.assertEqual(item["description"], "Text.")
        for bad in ("🟠&nbsp;Core", "🟢&nbsp;Missing"):
            readme.write_text(header + row.replace("🟢&nbsp;Core", bad))
            with self.assertRaisesRegex(ValueError, "Unknown proof label"):
                Catalog(index)

    def test_catalog_only(self):
        index = self.root / "tools"
        index.mkdir()
        (index / "packages.json").write_text("{}")
        (self.root / "README.md").write_text(
            "## Libraries\n### Formats\n| [sample](https://github.com/a/sample) | ⚪ Unclassified | Sample |\n"
        )
        catalog = Catalog(index)
        self.assertFalse(catalog.get("sample")["installable"])
        with self.assertRaises(ValueError):
            catalog.plan(["sample"])

    def test_changed_owner(self):
        index = self.root / "tools"
        index.mkdir()
        (index / "packages.json").write_text(json.dumps(self.catalog.plan(["url"])))
        (self.root / "README.md").write_text(
            "## Libraries\n| [url-rattle](https://github.com/b/url-rattle) | ⚪ Unclassified | Sample |\n"
        )
        with self.assertRaises(ValueError):
            Catalog(index)

    def test_commented_dependency(self):
        self.project.module.write_text('# bazel_dep(name = "rattle")\n')
        self.cli("init", success=False)
        self.assertFalse(self.project.manifest.exists())
        self.project.module.write_text('bazel_dep(\n name="rattle",\n)\n')
        self.cli("init")
        self.project.module.write_text('# bazel_dep(name = "rattle")\n' + INCLUDE)
        self.cli("check", success=False)

    def test_conflicting_declarations(self):
        self.project.init(None)
        existing = self.project.module.read_text()
        for extra in ['bazel_dep(name = "url_rattle")',
                      'local_path_override(module_name = "url_rattle", path="../url")']:
            self.project.module.write_text(existing + extra)
            self.cli("add", "url", success=False)
            self.assertEqual({}, self.cli("check"))
        self.project.module.write_text(existing + INCLUDE)
        self.cli("check", success=False)

    def test_metadata_only_change(self):
        self.project.init(None)
        pins = self.project.change("add", ["url"])
        pins["url-rattle"]["target"] = "//url:old"
        self.project.save(pins)
        result = subprocess.check_output([sys.executable, str(TOOLS / "fang"), "outdated"],
                                         cwd=self.root, text=True)
        self.assertIn("target  //url:old -> //url:url", result)
        self.assertNotIn("revision", result)
