#!/usr/bin/env python3
"""Print a table of links found in index.html."""

from html.parser import HTMLParser
from pathlib import Path

import pandas as pd


class _LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self._href = None
        self._text = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "a":
            self._href = dict(attrs).get("href")
            self._text = []

    def handle_data(self, data):
        if self._href is not None:
            self._text.append(data)

    def handle_endtag(self, tag):
        if tag.lower() == "a" and self._href is not None:
            self.links.append(
                {"href": self._href, "text": " ".join("".join(self._text).split())}
            )
            self._href = None
            self._text = []


def get_links(path):
    """Return links in an HTML file as a DataFrame."""
    parser = _LinkParser()
    parser.feed(Path(path).read_text(encoding="utf-8"))
    return pd.DataFrame(parser.links, columns=["href", "text"])


def main():
    index_path = Path(__file__).resolve().parent.parent / "index.html"
    links = get_links(index_path)
    print(links.to_string(index=False))
    print(f"Found {len(links)} links.")


if __name__ == "__main__":
    main()
