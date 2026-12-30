"""Check the static catalog and every detail page against Fang's checkout data."""

from html import escape, unescape
from importlib.util import find_spec
from pathlib import Path
import re
import shlex
from tempfile import TemporaryDirectory
import unittest
from urllib.parse import parse_qs, urlsplit
from xml.etree import ElementTree

from build import CANONICAL, Catalog, bazel, build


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
    def test_phone_examples(self):
        from playwright.sync_api import sync_playwright

        with sync_playwright() as playwright, playwright.chromium.launch(channel="chrome") as browser:
            page = browser.new_page(viewport={"width": 320, "height": 568}, has_touch=True)
            page.route("https://**/*", lambda route: route.abort())
            page.goto((self.root / "examples" / "index.html").as_uri())
            query = page.get_by_role("searchbox")
            controls = page.get_by_role("search")
            self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
            page.evaluate("window.scrollBy(0, 800)")
            self.assertAlmostEqual(controls.bounding_box()["y"], page.locator(".site-header").bounding_box()["height"])
            query.tap()
            query.press_sequentially("ethereum")
            first = page.locator(".resources li:visible > a").first.bounding_box()
            bar = controls.bounding_box()
            self.assertGreaterEqual(first["y"], bar["y"] + bar["height"] - 1)
            self.assertLess(first["y"] + first["height"], 568)
            self.assertGreaterEqual(first["height"], 44)
            query.press("Enter")
            self.assertFalse(query.evaluate("field => field === document.activeElement"))
            clear = page.get_by_role("button", name="Clear search")
            self.assertGreaterEqual(clear.bounding_box()["height"], 44)
            clear.tap()
            self.assertEqual(query.input_value(), "")
            page.set_viewport_size({"width": 640, "height": 320})
            self.assertEqual(controls.evaluate("el => getComputedStyle(el).position"), "static")

    @unittest.skipUnless(find_spec("playwright"), "Browser checks require Playwright and Chrome")
    def test_examples_search(self):
        from playwright.sync_api import sync_playwright

        self.assertNotIn("examples.js", self.index)
        url = (self.root / "examples" / "index.html").as_uri() + "?q=ETH_RATTLE"
        with sync_playwright() as playwright, playwright.chromium.launch(channel="chrome") as browser:
            page = browser.new_page(viewport={"width": 390, "height": 800})
            page.route("https://**/*", lambda route: route.abort())
            page.goto(url)
            query = page.get_by_role("searchbox", name="Search examples and applications")
            links = page.locator(".resources li:visible > a")
            self.assertEqual(links.all_text_contents(), ["eth-rattle"])
            self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))

            query.fill("ethereum consensus")
            page.wait_for_url("**?q=ethereum+consensus")
            page.reload()
            self.assertIn("eth-cl-rattle", links.all_text_contents())
            self.assertNotIn("eth-rattle", links.all_text_contents())

            query.fill("no-such-application")
            self.assertEqual(links.count(), 0)
            self.assertEqual(page.get_by_role("status").inner_text(), "No examples match.")
            page.get_by_role("button", name="Clear search").click()
            page.wait_for_url(url.split("?")[0])
            self.assertTrue(query.evaluate("field => field === document.activeElement"))
            all_names = links.all_text_contents()
            self.assertIn("eth-rattle", all_names)

            static = browser.new_page(java_script_enabled=False)
            static.route("https://**/*", lambda route: route.abort())
            static.goto(url)
            self.assertFalse(static.locator("#example-search").is_visible())
            self.assertEqual(static.locator(".resources li:visible > a").all_text_contents(), all_names)

    @unittest.skipUnless(find_spec("playwright"), "Browser checks require Playwright and Chrome")
    def test_phone_catalog_toolbar(self):
        from playwright.sync_api import expect, sync_playwright

        with sync_playwright() as playwright, playwright.chromium.launch(channel="chrome") as browser:
            page = browser.new_page(viewport={"width": 320, "height": 568}, has_touch=True)
            page.route("https://**/*", lambda route: route.abort())
            url = (self.root / "index.html").as_uri() + "?proof=Core&order=name#libraries"
            page.goto(url)
            page.evaluate("document.fonts.ready")
            toolbar = page.locator("#catalog-controls")
            toggle = page.get_by_role("button", name=re.compile("^Filters"))
            query = page.get_by_role("searchbox")
            proof = page.locator("#proof-filter")
            expect(toggle).to_have_attribute("aria-expanded", "false")
            expect(toggle).to_contain_text("(1)")
            expect(proof).to_be_hidden()
            self.assertLessEqual(toolbar.bounding_box()["height"], 112)
            self.assertGreaterEqual(toggle.bounding_box()["height"], 44)
            self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))

            toggle.tap()
            expect(toggle).to_have_attribute("aria-expanded", "true")
            expect(proof).to_contain_text("Core")
            expect(page.locator("#order")).to_contain_text("By name")
            proof.tap()
            page.keyboard.press("Escape")
            expect(proof).to_be_focused()
            page.keyboard.press("Escape")
            expect(toggle).to_be_focused()
            expect(proof).to_be_hidden()
            self.assertEqual(page.url, url)

            query.fill("aes")
            query.press("Enter")
            expect(query).not_to_be_focused()
            expect(page.locator(".library-name:visible").first).to_be_in_viewport()
            page.get_by_role("button", name="Clear filters").tap()
            expect(query).to_be_focused()
            expect(toggle).not_to_contain_text("(1)")
            page.set_viewport_size({"width": 768, "height": 1024})
            expect(toggle).to_be_hidden()
            expect(proof).to_be_visible()
            expect(page.locator("#order")).to_contain_text("By name")

    @unittest.skipUnless(find_spec("playwright"), "Browser checks require Playwright and Chrome")
    def test_phone_copy_feedback(self):
        from playwright.sync_api import expect, sync_playwright

        with sync_playwright() as playwright, playwright.chromium.launch(channel="chrome") as browser:
            page = browser.new_page(viewport={"width": 320, "height": 568}, has_touch=True)
            page.route("https://**/*", lambda route: route.abort())
            page.add_init_script("""Object.defineProperty(navigator, "clipboard", {
                value: {writeText: async text => { window.copied = text; }}
            })""")
            page.goto((self.root / "libs/light-poseidon/index.html").as_uri() + "#fang")
            page.evaluate("document.fonts.ready")
            command = page.locator(".fang-command")
            button = command.get_by_role("button")
            for preview in (False, True):
                with self.subTest(preview=preview):
                    page.locator("#dry-run").set_checked(preview)
                    height = command.bounding_box()["height"]
                    width = button.bounding_box()["width"]
                    button.tap()
                    expect(button).to_have_text("Copied")
                    self.assertEqual(page.evaluate("window.copied"), command.locator("code").inner_text())
                    self.assertEqual(command.bounding_box()["height"], height)
                    self.assertEqual(button.bounding_box()["width"], width)

    @unittest.skipUnless(find_spec("playwright"), "Browser checks require Playwright and Chrome")
    def test_phone_library_targets(self):
        from playwright.sync_api import sync_playwright

        with sync_playwright() as playwright, playwright.chromium.launch(channel="chrome") as browser:
            page = browser.new_page(viewport={"width": 375, "height": 667}, has_touch=True)
            page.route("https://**/*", lambda route: route.abort())
            page.goto((self.root / "index.html").as_uri() + "?q=aes#libraries")
            for selector in (".library-actions a", ".library-actions button", "td:last-child a"):
                box = page.locator(selector + ":visible").first.bounding_box()
                self.assertGreaterEqual(min(box["height"], box["width"]), 44)
            page.goto((self.root / "libs/aes/index.html").as_uri() + "#fang")
            page.locator(".declarations summary").tap()
            buttons = page.locator(".copy-value, .fang-command button")
            self.assertEqual(buttons.count(), 5)
            for button in buttons.all():
                box = button.bounding_box()
                self.assertGreaterEqual(min(box["height"], box["width"]), 44)

    @unittest.skipUnless(find_spec("playwright"), "Browser checks require Playwright and Chrome")
    def test_phone_links_without_javascript(self):
        from playwright.sync_api import sync_playwright

        with sync_playwright() as playwright, playwright.chromium.launch(channel="chrome") as browser:
            page = browser.new_page(viewport={"width": 375, "height": 667}, java_script_enabled=False)
            page.route("https://**/*", lambda route: route.abort())
            for route, fragment, heading in (
                ("index.html", "libraries", "#category-label"),
                ("libs/aes/index.html", "fang", "#fang h2"),
            ):
                with self.subTest(fragment=fragment):
                    page.goto((self.root / route).as_uri() + "#" + fragment)
                    header = page.locator(".site-header").bounding_box()
                    self.assertGreater(page.evaluate("scrollY"), 0)
                    self.assertGreaterEqual(page.locator(heading).bounding_box()["y"], header["height"])

    @unittest.skipUnless(find_spec("playwright"), "Browser checks require Playwright and Chrome")
    def test_mobile_resource_links(self):
        from playwright.sync_api import sync_playwright

        with sync_playwright() as playwright, playwright.chromium.launch(channel="chrome") as browser:
            page = browser.new_page(viewport={"width": 320, "height": 568}, has_touch=True)
            page.route("https://**/*", lambda route: route.abort())
            for route in ("start", "tools", "examples"):
                with self.subTest(route=route):
                    page.goto((self.root / route / "index.html").as_uri())
                    links = page.locator(".resources li > a")
                    self.assertGreater(links.count(), 0)
                    self.assertTrue(links.evaluate_all("""links => links.every(link =>
                      link.offsetHeight >= 44 && link.offsetWidth === link.parentElement.clientWidth
                    )"""))
                    self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))

    @unittest.skipUnless(find_spec("playwright"), "Browser checks require Playwright and Chrome")
    def test_mobile_filter_counts(self):
        from playwright.sync_api import sync_playwright

        with sync_playwright() as playwright, playwright.chromium.launch(channel="chrome") as browser:
            page = browser.new_page(viewport={"width": 320, "height": 568}, has_touch=True)
            page.route("https://**/*", lambda route: route.abort())
            page.goto((self.root / "index.html").as_uri() + "?proof=Core#libraries")
            page.locator("#filter-toggle").tap()
            categories = page.locator("#category-filter")
            proof = page.locator("#proof-filter")
            menu = page.get_by_role("menu")

            def check_counts(trigger, desktop):
                trigger.tap()
                counts = menu.locator(".count").all_text_contents()
                expected = page.locator(desktop).all_text_contents()
                if trigger == proof:
                    expected.insert(0, str(sum(map(int, expected))))
                self.assertEqual(counts, expected)
                self.assertTrue(menu.evaluate("el => el.scrollWidth <= el.clientWidth"))
                return counts

            counts = check_counts(categories, "#category-links span")
            core_count = self.index.count('data-proof="Core"')
            self.assertEqual(int(counts[0]), core_count)
            self.assertEqual(sum(map(int, counts[1:])), core_count)
            menu.get_by_role("menuitemradio").nth(1).tap()
            self.assertEqual(categories.locator(".select-value").inner_text(),
                             page.locator("#category-links a").nth(1).evaluate("a => a.firstChild.textContent"))
            check_counts(proof, ".proof-filters .count")
            page.keyboard.press("Escape")
            page.get_by_role("searchbox").fill("no-such-library")
            self.assertEqual(set(check_counts(proof, ".proof-filters .count")), {"0"})
            page.keyboard.press("Escape")
            page.locator("#reset").tap()
            total = str(len(self.catalog.libraries))
            self.assertEqual(check_counts(categories, "#category-links span")[0], total)
            page.keyboard.press("Escape")
            page.set_viewport_size({"width": 768, "height": 1024})
            self.assertEqual(proof.locator(".select-value").inner_text(), "All scopes")
            self.assertEqual(check_counts(proof, ".proof-filters .count")[0], total)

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

    @unittest.skipUnless(find_spec("playwright"), "Browser checks require Playwright and Chrome")
    def test_open_catalog_menus_follow_scroll(self):
        from playwright.sync_api import sync_playwright

        with sync_playwright() as playwright, playwright.chromium.launch(channel="chrome") as browser:
            page = browser.new_page(viewport={"width": 375, "height": 667}, has_touch=True)
            page.route("https://**/*", lambda route: route.abort())
            page.goto((self.root / "index.html").as_uri())
            page.evaluate("document.fonts.ready")
            page.locator("#filter-toggle").tap()
            header = page.locator(".site-header").bounding_box()["height"]
            for selector in ("#category-filter", "#proof-filter", "#order"):
                with self.subTest(selector=selector):
                    page.evaluate("window.scrollTo(0, 0)")
                    trigger = page.locator(selector)
                    trigger.tap()
                    menu = page.get_by_role("menu")
                    self.assertLess(menu.bounding_box()["y"], trigger.bounding_box()["y"])
                    page.keyboard.press("End")
                    # Shrink the open menu, then scroll until the toolbar sticks.
                    for y in (92, 500):
                        page.evaluate("""y => new Promise(resolve => {
                          window.addEventListener("scroll", () => requestAnimationFrame(() => resolve()), { once: true });
                          window.scrollTo(0, y);
                        })""", y)
                        box = menu.bounding_box()
                        self.assertGreaterEqual(box["y"], header)
                        self.assertLessEqual(box["y"] + box["height"], 667)
                        last = menu.get_by_role("menuitemradio").last
                        self.assertTrue(last.evaluate("el => el === document.activeElement"))
                        self.assertTrue(menu.evaluate("""el => {
                          const top = el.getBoundingClientRect().top + el.clientTop;
                          const option = document.activeElement.getBoundingClientRect();
                          return option.top >= top - 1 && option.bottom <= top + el.clientHeight + 1;
                        }"""), f"Focused option clipped at scroll position {y}")
                    page.keyboard.press("Escape")
                    self.assertFalse(menu.is_visible())
                    self.assertTrue(trigger.evaluate("el => el === document.activeElement"))

    @unittest.skipUnless(find_spec("playwright"), "Browser checks require Playwright and Chrome")
    def test_catalog_focus_clears_sticky_controls(self):
        from playwright.sync_api import sync_playwright

        with sync_playwright() as playwright, playwright.chromium.launch(channel="chrome") as browser:
            page = browser.new_page(has_touch=True)
            page.route("https://**/*", lambda route: route.abort())
            for width, height, search in [(375, 667, ""), (390, 844, "?order=name&proof=Core")]:
                with self.subTest(width=width):
                    page.set_viewport_size({"width": width, "height": height})
                    page.goto((self.root / "index.html").as_uri() + search + "#libraries")
                    page.evaluate("document.fonts.ready")
                    page.locator("#library-query").focus()
                    for key in ("Tab", "Shift+Tab"):
                        for _ in range(32):
                            page.keyboard.press(key)
                            hidden = page.evaluate("""() => {
                              const target = document.activeElement;
                              if (!target.closest(".library-group")) return false;
                              const top = target.getBoundingClientRect().top;
                              const bar = document.querySelector("#catalog-controls");
                              return top < bar.getBoundingClientRect().bottom - 1;
                            }""")
                            self.assertFalse(hidden, f"{key} hid a catalog control")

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

    @unittest.skipUnless(find_spec("playwright"), "Browser checks require Playwright and Chrome")
    def test_return_to_results_after_browsing_neighbors(self):
        from playwright.sync_api import sync_playwright

        def serve(route):
            path = self.root / urlsplit(route.request.url).path.lstrip("/")
            route.fulfill(path=path / "index.html" if path.is_dir() else path)

        with sync_playwright() as playwright, playwright.chromium.launch(channel="chrome") as browser:
            page = browser.new_page(viewport={"width": 375, "height": 667})
            page.route("https://**/*", lambda route: route.abort())
            page.route(CANONICAL + "**", serve)
            results = CANONICAL + "?q=rattle&proof=Core&order=name&page=2#libraries"
            page.goto(results)
            rows = page.locator(".library-name:visible")
            expected = rows.all_text_contents()
            self.assertTrue(expected)
            # Pick a result that has a successor in its own category.
            rows.nth(1).click()
            back = page.locator("#back-to-libraries")
            self.assertEqual(back.get_attribute("href"), results)
            start = page.url
            for direction in ("next", "previous"):
                page.locator(f".category-browser a.{direction}").click()
                self.assertEqual(back.get_attribute("href"), results)
                page.wait_for_url(page.locator('link[rel="canonical"]').get_attribute("href"))
            self.assertEqual(page.url, start)
            page.reload()
            back.click()
            self.assertEqual(page.url, results)
            self.assertEqual(rows.all_text_contents(), expected)

            page.goto(start, referer="https://outside.example/?q=other")
            self.assertEqual(back.inner_text(), "Libraries")
            page.goto(start, referer="")
            self.assertEqual(back.inner_text(), "Libraries")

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
                    info = re.search(r"<code>(fang info [^<]+)</code>", page)[1]
                    package = item["name"].removesuffix("-rattle")
                    arguments = ["fang", "info"]
                    if package.startswith("-"):
                        arguments.append("--")
                    self.assertEqual(shlex.split(unescape(info)), [*arguments, package])
                    self.assertEqual(self.catalog.get(package), item)
                    self.assertNotIn("Bazel declarations", page)
                    self.assertIn('href="https://fang.rattle.to/builder/"', page)
                    self.assertNotIn('?libs=', page)
                    continue
                package = re.search(r'data-command="fang add ([^"]+)"', row)[1]
                self.assertEqual(self.catalog.get(package, install=True), item)
                self.assertIn(f'href="./{path}#fang"', row)
                self.assertIn(f'<code>fang add {package}</code>', page)
                for route in ("builder", "quickstart"):
                    self.assertIn(f'href="https://fang.rattle.to/{route}/?libs={package}"', page)
                self.assertIn(f'href="{item["evidence"]}"', page)
                self.assertIn(f'href="{item["skill"]}"', page)
                self.assertIn(f'href="{item["url"]}/blob/{item["revision"]}/README.md"', page)
                plan = bazel(self.catalog.plan([package]))
                self.assertIn(escape(plan[plan.index("bazel_dep("):].rstrip()), page)
                for key in ("revision", "label"):
                    self.assertIn(f'<code>{item[key]}</code>', page)
