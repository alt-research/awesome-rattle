"""Check the static catalog and every detail page against Fang's checkout data."""

import base64
import hashlib
from html import escape
from importlib.util import find_spec
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest
from urllib.parse import parse_qs, urlsplit
from xml.etree import ElementTree

from build import CANONICAL, Catalog, bazel, build


class FangHeaders(unittest.TestCase):
    def test_inline_scripts_match_csp(self):
        fang = Path(__file__).parent / "fang"
        html = (fang / "index.html").read_text()
        scripts = re.findall(r'<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>', html, re.S)
        headers = (fang / "_headers").read_text()
        policy = next(line for line in headers.splitlines() if "Content-Security-Policy:" in line)
        allowed = set(re.findall(r"'sha256-[^']+'", policy))
        expected = {
            "'sha256-" + base64.b64encode(hashlib.sha256(script.encode()).digest()).decode() + "'"
            for script in scripts
        }
        self.assertTrue(scripts)
        self.assertEqual(allowed, expected)
        self.assertNotIn("'unsafe-inline'", policy)


class LibraryPages(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        directory = TemporaryDirectory()
        cls.addClassCleanup(directory.cleanup)
        cls.root = Path(directory.name)
        build(cls.root)
        cls.index = (cls.root / "index.html").read_text(encoding="utf-8")
        cls.catalog = Catalog()

    @unittest.skipUnless(find_spec("playwright"), "Browser checks require Playwright and Chrome")
    def test_search_order_after_clearing_query(self):
        from playwright.sync_api import sync_playwright

        with sync_playwright() as playwright, playwright.chromium.launch(channel="chrome") as browser:
            page = browser.new_page()
            page.route("https://**/*", lambda route: route.abort())
            index_url = (self.root / "index.html").as_uri()
            page.goto(index_url)
            query = page.locator("#library-query")
            order = page.locator("#order-label")

            query.fill("serde-json")
            self.assertEqual(order.inner_text(), "Best match")
            query.clear()
            self.assertEqual(order.inner_text(), "By category")
            self.assertNotIn("order", parse_qs(urlsplit(page.url).query))

            query.fill("serde-json")
            page.locator("#order").click()
            page.get_by_role("menuitemradio", name="By category").click()
            query.clear()
            query.fill("serde-json")
            self.assertEqual(order.inner_text(), "By category")
            self.assertTrue(page.locator("#library-list").is_visible())

            query.clear()
            self.assertEqual(parse_qs(urlsplit(page.url).query).get("order"), ["category"])
            page.reload()
            query.fill("serde-json")
            self.assertEqual(order.inner_text(), "By category")

            page.locator("#order").click()
            page.get_by_role("menuitemradio", name="Best match").click()
            page.locator("#reset").click()
            self.assertEqual(order.inner_text(), "Best match")
            self.assertTrue(page.locator("#library-list").is_visible())

            # Choosing the already displayed default is also an explicit choice.
            page.goto(index_url)
            page.locator("#order").click()
            page.get_by_role("menuitemradio", name="By category").click()
            query.fill("serde-json")
            self.assertEqual(order.inner_text(), "By category")

    def test_detail_routes(self):
        routes = re.findall(r'class="library-name" href="\./(libs/[^"]+/)"', self.index)
        self.assertEqual(len(routes), len(self.catalog.libraries))
        sitemap = ElementTree.parse(self.root / "sitemap.xml")
        urls = {node.text for node in sitemap.iterfind(".//{*}loc")}
        for route in routes:
            with self.subTest(route=route):
                page = (self.root / route / "index.html").read_text(encoding="utf-8")
                self.assertIn(CANONICAL + route, urls)
                self.assertIn(f'rel="canonical" href="{CANONICAL}{route}"', page)
                self.assertIn('href="../../styles.css?', page)
                self.assertNotIn('src="../../catalog.js', page)

    def test_category_navigation(self):
        for table in re.findall(r"<tbody>(.*?)</tbody>", self.index, re.S):
            names = re.findall(r'class="library-name" href="\./libs/([^/]+)/"', table)
            for index, name in enumerate(names):
                with self.subTest(library=name):
                    page = (self.root / "libs" / name / "index.html").read_text(encoding="utf-8")
                    browser = re.search(r'<nav class="category-browser".*?</nav>', page, re.S)[0]
                    self.assertEqual(browser.count('href="#sheet"'), len(names))
                    self.assertIn(f"Library {index + 1} of {len(names)}", browser)
                    neighbors = [names[i] for i in (index - 1, index + 1) if 0 <= i < len(names)]
                    self.assertEqual(re.findall(r'href="\.\./([^/]+)/"', browser), neighbors)

    def test_library_actions(self):
        rows = re.findall(r'<tr data-proof="[^"]+">(.+?)</tr>', self.index)
        self.assertEqual(len(rows), len(self.catalog.libraries))
        for row in rows:
            path, name = re.search(r'class="library-name" href="\./([^"]+)">([^<]+)</a>', row).groups()
            with self.subTest(name=name):
                item = self.catalog.get(name)
                page = (self.root / path / "index.html").read_text(encoding="utf-8")
                self.assertIn(f'<h1>{name}</h1>', page)
                self.assertIn(f'href="{item["url"]}"', page)
                self.assertIn(escape(item["proof"]), page)
                if not item["installable"]:
                    self.assertIn("Catalog only", row)
                    self.assertIn("Catalog only", page)
                    self.assertNotIn("fang add ", row + page)
                    info = re.search(r"<code>fang info ([^<]+)</code>", page)[1]
                    self.assertEqual(self.catalog.get(info), item)
                    self.assertNotIn("Bazel declarations", page)
                    continue
                package = re.search(r'data-command="fang add ([^"]+)"', row)[1]
                self.assertEqual(self.catalog.get(package, install=True), item)
                self.assertIn(f'href="./{path}#fang"', row)
                self.assertIn(f'<code>fang add {package}</code>', page)
                self.assertIn(f'href="{item["evidence"]}"', page)
                self.assertIn(f'href="{item["skill"]}"', page)
                self.assertIn(f'href="{item["url"]}/blob/{item["revision"]}/README.md"', page)
                plan = bazel(self.catalog.plan([package]))
                self.assertIn(escape(plan[plan.index("bazel_dep("):].rstrip()), page)
                for key in ("revision", "label"):
                    self.assertIn(f'<code>{item[key]}</code>', page)
