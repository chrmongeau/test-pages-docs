import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from tools.count_links import get_links, main


class CountLinksTests(unittest.TestCase):
    def test_builds_table_of_links(self):
        with tempfile.TemporaryDirectory() as directory:
            html_path = Path(directory) / "index.html"
            html_path.write_text(
                '<a href="/first">First page</a>'
                '<a href="/second"><b>Second</b> page</a>',
                encoding="utf-8",
            )

            links = get_links(html_path)

        self.assertEqual(list(links.columns), ["href", "text"])
        self.assertEqual(
            links.to_dict("records"),
            [
                {"href": "/first", "text": "First page"},
                {"href": "/second", "text": "Second page"},
            ],
        )

    def test_main_prints_link_count(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            main()

        self.assertIn("Found 4 links.", output.getvalue())


if __name__ == "__main__":
    unittest.main()
