"""Verify Fang's static catalog and the round trip between the three entry points."""

import base64
from hashlib import sha256
from html import unescape
from importlib.util import find_spec
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
import unittest
from urllib.parse import urlsplit

from build import CANONICAL, Catalog, bazel, build


FANG = "https://fang.rattle.to/"


class FangPages(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        directory = TemporaryDirectory()
        cls.addClassCleanup(directory.cleanup)
        cls.awesome = Path(directory.name) / "awesome"
        cls.fang = Path(directory.name) / "fang"
        build(cls.awesome)
        script = Path(__file__).parent / "fang" / "build.sh"
        subprocess.run(["sh", script, cls.fang], check=True)
        cls.catalog = Catalog()
        headers = (cls.fang / "_headers").read_text(encoding="utf-8")
        cls.policy = re.search(r"Content-Security-Policy: (.+)", headers)[1]

    def test_inline_scripts_match_csp(self):
        allowed = set(re.findall(r"'sha256-[^']+'", self.policy))
        self.assertNotIn("'unsafe-inline'", self.policy)
        for route in ("", "builder/", "quickstart/"):
            html = (self.fang / route / "index.html").read_text(encoding="utf-8")
            scripts = re.findall(r'<script(?![^>]*\bsrc=)([^>]*)>(.*?)</script>', html, re.S)
            # Only the inert catalog data varies with the set of packages.
            expected = {
                "'sha256-" + base64.b64encode(sha256(script.encode()).digest()).decode() + "'"
                for attrs, script in scripts if 'type="application/json"' not in attrs
            }
            self.assertTrue(expected)
            self.assertEqual(allowed, expected, route)

    def test_install_commands(self):
        text = (self.fang / "llms.txt").read_text(encoding="utf-8")
        install = re.search(r"^go install .+@v[0-9.]+$", text, re.M)[0]
        for route in ("", "quickstart/"):
            html = (self.fang / route / "index.html").read_text(encoding="utf-8")
            self.assertIn(f"<!--email_off-->{install}<!--/email_off-->", html.replace("<wbr>", ""))

    def test_static_project_command(self):
        html = (self.fang / "quickstart/index.html").read_text(encoding="utf-8")
        command = re.search(r'<code id="new-command">(.+?)</code>', html, re.S)[1]
        self.assertEqual(unescape(command), "fang new demo --rattle ../rattle/rattle && cd ./demo")

    def test_assets_and_catalog(self):
        for route in ("", "builder/", "quickstart/"):
            html = (self.fang / route / "index.html").read_text(encoding="utf-8")
            self.assertIn(f'rel="canonical" href="{FANG}{route}"', html)
            script = route.rstrip("/") or "commands"
            assets = ["style.css", "navigation.js", "dropdown.js", script + ".js"]
            digest = sha256(b"".join((self.fang / asset).read_bytes() for asset in assets)).hexdigest()[:12]
            for asset in assets:
                self.assertIn(f'{asset}?v={digest}"', html)
            if not route:
                continue
            data = json.loads(re.search(r'<script id="[^"]+" type="application/json">(.+?)</script>', html)[1])
            if route == "builder/":
                builder = data
            else:
                quickstart = data

        self.assertEqual(len(builder["libraries"]), len(self.catalog.libraries))
        for entry in builder["libraries"]:
            name = entry["name"]
            with self.subTest(name=name):
                item = self.catalog.get(name)
                self.assertEqual(entry["proof"], item["proof"])
                self.assertTrue(entry["details"].startswith(CANONICAL + "libs/"))
                self.assertTrue((self.awesome / entry["details"].removeprefix(CANONICAL) / "index.html").is_file())
                self.assertEqual(name in quickstart, item["installable"])
                self.assertEqual("pin" in entry, item["installable"])
                if item["installable"]:
                    self.assertEqual(quickstart[name]["details"], entry["details"])
                    self.assertEqual(quickstart[name]["module"], item["module"])
                    self.assertEqual(quickstart[name]["crate"], item["target"].split(":")[-1])
                    self.assertEqual(entry["pin"]["revision"], item["revision"])
                    self.assertEqual(entry["evidence"], item["evidence"])
                    self.assertEqual(builder["header"] + "\n\n" + entry["bazel"] + "\n",
                                     bazel(self.catalog.plan([name])))

    def serve(self, route):
        url = urlsplit(route.request.url)
        root = {"fang.rattle.to": self.fang, "rattle.to": self.awesome}.get(url.hostname)
        if root is None:
            route.abort()
            return
        path = root / url.path.lstrip("/")
        headers = {"Content-Security-Policy": self.policy} if root == self.fang else {}
        route.fulfill(path=path / "index.html" if path.is_dir() else path, headers=headers)

    @unittest.skipUnless(find_spec("playwright"), "Browser checks require Playwright and Chrome")
    def test_quickstart_project_names(self):
        from playwright.sync_api import expect, sync_playwright

        with sync_playwright() as playwright, playwright.chromium.launch(channel="chrome") as browser:
            page = browser.new_page()
            page.route("https://**/*", self.serve)
            project = page.locator("#project")
            command = page.locator("#new-command")
            error = page.locator("#project-error")
            for query, library, names in [
                ("", "adler2", ("adler2", "adler2_rattle")),
                ("?libs=url,serde_json", "serde_json", ("json_value", "serde_json_rattle")),
            ]:
                page.goto(FANG + "quickstart/" + query + "#new")
                for name in names:
                    with self.subTest(name=name):
                        project.fill(name)
                        expect(project).to_have_attribute("aria-invalid", "true")
                        expect(error).to_contain_text(library)
                        expect(command).to_be_hidden()
                        expect(command).to_have_text("")

            # A crate outside the current selection is a valid project name.
            project.fill("adler2")
            expect(project).to_have_attribute("aria-invalid", "false")
            expect(error).to_be_empty()
            expect(command).to_be_visible()
            expect(command).to_have_text("fang new adler2 --rattle ../rattle/rattle && cd ./adler2")

    @unittest.skipUnless(find_spec("playwright"), "Browser checks require Playwright and Chrome")
    def test_builder_and_quickstart(self):
        from playwright.sync_api import expect, sync_playwright

        with sync_playwright() as playwright, playwright.chromium.launch(channel="chrome") as browser:
            page = browser.new_page()
            page.route("https://**/*", self.serve)
            page.set_default_timeout(5000)
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.goto(CANONICAL + "libs/serde_json/")
            page.locator("#dry-run").check()
            page.get_by_text("Open in Builder").click()
            output = page.locator("#snippet")
            expect(output).to_have_text("fang add serde_json --dry-run")
            page.locator("#find").fill("adler2")
            page.get_by_role("button", name="Add adler2", exact=True).click()
            self.assertEqual(output.text_content(), "fang add serde_json adler2 --dry-run")
            pins = self.catalog.plan(["adler2", "serde_json"])
            page.locator("#bazel").click()
            self.assertEqual(output.text_content(), bazel(pins))
            page.keyboard.press("ArrowRight")
            page.reload()
            self.assertEqual(json.loads(output.text_content()), {"packages": pins, "bazel": bazel(pins)})

            page.locator(".start-link a").click()
            page.locator("#next-step").click()
            picker = page.get_by_role("button", name="Library to inspect serde_json")
            picker.scroll_into_view_if_needed()
            command = page.locator("#search-command")
            command_y = command.bounding_box()["y"]
            scroll_y = page.evaluate("window.scrollY")
            picker.click()
            expect(page.get_by_role("menuitemradio", name="serde_json")).to_be_checked()
            self.assertEqual(command.bounding_box()["y"], command_y)
            self.assertEqual(page.evaluate("window.scrollY"), scroll_y)
            page.keyboard.press("ArrowDown")
            page.keyboard.press("Enter")
            expect(page.locator("#inspect-value")).to_have_text("adler2")
            expect(page.locator("#inspect-name")).to_be_focused()
            self.assertEqual(command.bounding_box()["y"], command_y)
            self.assertEqual(command.text_content(), "fang search --kind library adler2")
            self.assertEqual(page.locator("#info-command").text_content(), "fang info adler2")
            expect(page.locator("#reference a")).to_have_attribute("href", CANONICAL + "libs/adler2/")
            page.locator("#next-step").click()
            page.locator("#project").fill("bad name")
            self.assertFalse(page.locator("#new-command").is_visible())
            page.locator("#project").fill("hello")
            self.assertEqual(page.locator("#new-command").text_content(),
                             "fang new hello --rattle ../rattle/rattle && cd ./hello")
            page.locator("#next-step").click()
            expect(page.locator("#add")).to_be_visible()
            self.assertEqual(page.locator("#preview-command").text_content(), "fang add serde_json adler2 --dry-run")
            self.assertFalse(page.locator("#add-command").is_visible())
            page.get_by_text("Edit in Builder").click()
            page.get_by_role("button", name="Remove serde_json").click()
            page.locator(".start-link a").click()
            expect(page.locator("#steps [aria-current]")).to_have_attribute("href", "#add")
            page.locator("#write-command summary").click()
            self.assertEqual(page.locator("#add-command").text_content(), "fang add adler2")
            page.locator("#next-step").click()
            expect(page.locator("#run")).to_be_visible()
            page.locator("#guide-selection a").click()
            expect(page).to_have_url(CANONICAL + "libs/adler2/")

            page.goto(FANG + "builder/?libs=SERDE-JSON-rattle,serde_json,unknown,%3Cscript%3E")
            self.assertEqual(output.text_content(), "fang add serde_json")
            self.assertTrue(page.locator("#selection-warning").is_visible())
            page.locator("#clear-all").click()
            self.assertTrue(page.locator("#unselected").is_visible())
            self.assertFalse(errors, errors)
