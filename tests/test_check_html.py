import tempfile
import unittest
from pathlib import Path

from tools.check_html import has_title


class CheckHtmlTests(unittest.TestCase):
    def test_detects_title_tag(self):
        with tempfile.TemporaryDirectory() as directory:
            html_path = Path(directory) / "index.html"
            html_path.write_text("<html><head><title>Example</title></head></html>")

            self.assertTrue(has_title(html_path))

    def test_detects_missing_title_tag(self):
        with tempfile.TemporaryDirectory() as directory:
            html_path = Path(directory) / "index.html"
            html_path.write_text("<html><head></head></html>")

            self.assertFalse(has_title(html_path))


if __name__ == "__main__":
    unittest.main()
