"""The Compare page keeps its side-by-side code examples; they were once lost in a data migration."""

import html
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class CompareExampleTests(unittest.TestCase):
    def test_every_example_is_on_the_built_page(self) -> None:
        subprocess.run([sys.executable, str(ROOT / "renderer" / "build_site.py")], check=True, capture_output=True)
        data = json.loads((ROOT / "data" / "site_data.json").read_text(encoding="utf-8"))
        page = (ROOT / "dist" / "compare" / "index.html").read_text(encoding="utf-8")
        self.assertEqual(len(data["compare_examples"]), 4)
        for example in data["compare_examples"]:
            for code in example["code"].values():
                self.assertIn(f"<pre><code>{html.escape(code)}</code></pre>", page, example["title"])


if __name__ == "__main__":
    unittest.main()
