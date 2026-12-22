#!/usr/bin/env python3
"""Post-build validation tests for Incident Clarity.

Validates that the Hugo + Blowfish migration produced a correct site.
Builds once with the exact CI command (hugo --gc --minify), then checks output.

Run from anywhere:
    python3 tests/test_build.py -v
"""

import json
import subprocess
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"


def build_site() -> None:
    subprocess.run(
        ["hugo", "--gc", "--minify"],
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
        # exact cyber-night2 palette value (near-black gray #191B22)
        self.assertIn("--color-neutral-900:25,  27,  34", self.css)

    def test_custom_css_applied(self):
        self.assertIn("text-align:justify", self.css)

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
