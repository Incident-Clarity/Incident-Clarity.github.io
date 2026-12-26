#!/usr/bin/env python3
"""Post-build validation tests for Incident Clarity.

Validates that the Hugo + Tracepoint migration produced a correct site.
Builds once with the exact CI command (hugo --gc --minify), then checks output.

Run from anywhere:
    python3 tests/test_build.py -v
"""

import json
import tempfile
import subprocess
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_build = tempfile.TemporaryDirectory()
PUBLIC = Path(_build.name)


def build_site() -> None:
    subprocess.run(
        ["hugo", "--gc", "--minify", "--destination", str(PUBLIC), "--baseURL", "https://incidentclarity.dpdns.org/"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )


class LinkExtractor(HTMLParser):
    """Collects root-relative src/href references from an HTML file."""

    def __init__(self) -> None:
        super().__init__()
        self.refs: list[str] = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if (
                name in ("src", "href")
                and value
                and value.startswith("/")
                and not value.startswith("//")
            ):
                self.refs.append(value)


class TestSiteStructureAndUI(unittest.TestCase):
    """Test 1: core pages exist and key UI components rendered.

    Regression test for the historical 'navigation bar missing' bug:
    if Hugo and the theme ever drift out of sync again, this fails.
    """

    @classmethod
    def setUpClass(cls):
        build_site()

    @staticmethod
    def read(rel: str) -> str:
        return (PUBLIC / rel).read_text(encoding="utf-8", errors="replace")

    def test_navbar_and_menus_rendered(self):
        html = self.read("index.html")
        self.assertIn("<header", html)  # the nav bar that kept disappearing
        for label in ("Posts", "Tags", "whoami", "Sections"):
            self.assertIn(label, html)

    def test_home_cards_and_controls(self):
        home = self.read("index.html")
        self.assertEqual(6, home.count("class=card "))
        for label in ("💜", "Aayan on X", 'class="sun"', 'class="moon"', 'class="drop"'):
            self.assertIn(label, home)
        self.assertIn("Unreleased", self.read("changelog/index.html"))

    def test_archive_navigation(self):
        self.assertIn("<h1>Posts</h1>", self.read("posts/index.html"))
        for path in ("posts", "categories/linux"):
            self.assertIn(f"href=/{path}/index.xml", self.read(f"{path}/index.html"))
        self.assertNotIn("/Linux-file-perm/", self.read("page/2/index.html"))
        self.assertNotIn("class=row", self.read("Linux-file-perm/index.html"))

    def test_search_index_populated(self):
        data = json.loads(self.read("index.json"))
        self.assertGreater(len(data), 10)

    def test_rss_feed_populated(self):
        self.assertIn("<item>", self.read("index.xml"))

    def test_sitemap_uses_custom_domain(self):
        self.assertIn("incidentclarity.dpdns.org", self.read("sitemap.xml"))


class TestAssetsAndTheme(unittest.TestCase):
    """Test 2: assets resolve, customizations applied, stripped libs gone."""

    @classmethod
    def setUpClass(cls):
        build_site()
        bundles = list(PUBLIC.glob("css/main.bundle.min.*.css"))
        assert bundles, "no compiled CSS bundle found"
        cls.css = "".join(
            p.read_text(encoding="utf-8", errors="replace") for p in bundles
        )

    def test_custom_scheme_applied(self):
        # CSS minifiers differ in how they preserve whitespace in custom properties.
        compact = "".join(self.css.split())
        self.assertIn("--color-neutral-900:25,27,34", compact)
        self.assertIn("[data-mode=blood]{--color-neutral-900:24,21,26", compact)

    def test_custom_css_applied(self):
        self.assertIn("system-ui,sans-serif", self.css)
        self.assertIn("/art/cyber-blood.svg", self.css)
        for weight in (400, 500, 700):
            for part in ("core", "extra"):
                font = f"fonts/tracepoint-mono-1.1-{weight}-{part}.woff2"
                self.assertIn(font, self.css)
                self.assertTrue((PUBLIC / font).is_file())

    def test_font_credits(self):
        self.assertIn("/licenses/", (PUBLIC / "index.html").read_text())
        credits = (PUBLIC / "licenses/index.html").read_text()
        self.assertIn("OpenMono inspired", credits)
        self.assertFalse(any("openmono" in file.name.lower() for file in (PUBLIC / "fonts").iterdir()))
        for notice in ("/fonts/Tracepoint-Mono-OFL.txt", "/blowfish-license.txt"):
            self.assertIn(notice, credits)
        license_text = (PUBLIC / "fonts/Tracepoint-Mono-OFL.txt").read_text()
        for credit in ("Renzhi Li", "Incident Clarity", "SIL Open Font License"):
            self.assertIn(credit, license_text)

    def test_tracepoint(self):
        home = (PUBLIC / "index.html").read_text()
        self.assertEqual(1, home.count("/art/cyber-night2.svg"))
        self.assertIn("Incident Clarity. All rights reserved.", home)
        for name in ("night", "nightfall", "cyber-night", "cyber-night2", "cyber-blood"):
            self.assertTrue((PUBLIC / "art" / f"{name}.svg").is_file())
        for path in ("index.json", "index.xml", "sitemap.xml", "index.html"):
            self.assertIn("blood-svg-generator", (PUBLIC / path).read_text())
        self.assertIn("data-mode=blood", home)
        self.assertTrue((PUBLIC / "blood-svg-generator/index.html").is_file())
        self.assertFalse((PUBLIC / "pvt/ISO-27001-QnA/index.html").exists())

    def test_no_broken_local_assets(self):
        """Every root-relative src/href must resolve to a file in public/."""
        broken = []
        for html_file in PUBLIC.rglob("*.html"):
            parser = LinkExtractor()
            parser.feed(html_file.read_text(encoding="utf-8", errors="replace"))
            for ref in parser.refs:
                path = ref.split("?")[0].split("#")[0]
                target = PUBLIC / path.lstrip("/")
                if path.endswith("/") or target.suffix == "":
                    target = target / "index.html"
                if not target.exists():
                    broken.append(f"{html_file.relative_to(PUBLIC)} -> {ref}")
        self.assertEqual([], broken)

    def test_stripped_libs_not_referenced(self):
        for html_file in PUBLIC.rglob("*.html"):
            content = html_file.read_text(
                encoding="utf-8", errors="replace"
            ).lower()
            for lib in ("mermaid", "katex", "jquery", "chart.min", "typeit"):
                self.assertNotIn(lib, content)


if __name__ == "__main__":
    unittest.main()
