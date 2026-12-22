#!/usr/bin/env python3
"""Check that index.html contains a title element."""

from html.parser import HTMLParser
from pathlib import Path


class _TitleParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.has_title = False

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "title":
            self.has_title = True


def has_title(path):
    parser = _TitleParser()
    parser.feed(Path(path).read_text(encoding="utf-8"))
    return parser.has_title


def main():
    index_path = Path(__file__).resolve().parent.parent / "index.html"
    if not has_title(index_path):
        print(f"{index_path} is missing a <title> tag")
        return 1
    print(f"{index_path} has a <title> tag")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
