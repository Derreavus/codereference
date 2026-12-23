"""Every built page links the favicon files, by a relative path that resolves (the site is served from a subfolder)."""

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DIST = ROOT / "dist"


class FaviconTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        subprocess.run([sys.executable, str(ROOT / "renderer" / "build_site.py")], check=True, capture_output=True)

    def test_every_page_links_icons_that_exist(self) -> None:
        for page in DIST.rglob("*.html"):
            hrefs = re.findall(r'href="([^"]*favicon/[^"]*)"', page.read_text(encoding="utf-8"))
            self.assertEqual(len(hrefs), 6, page)
            for href in hrefs:
                self.assertFalse(href.startswith("/"), f"{page}: {href} would miss the site's subfolder")
                self.assertTrue((page.parent / href).is_file(), f"{page}: {href} does not resolve")

    def test_manifest_icons_resolve(self) -> None:
        manifest = DIST / "favicon" / "site.webmanifest"
        for icon in json.loads(manifest.read_text(encoding="utf-8"))["icons"]:
            self.assertTrue((manifest.parent / icon["src"]).is_file(), icon["src"])


if __name__ == "__main__":
    unittest.main()
