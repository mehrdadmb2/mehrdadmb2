from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from refresh_blog_feed import parse_atom_feed, render_feed, replace_blog_section  # noqa: E402


class RefreshBlogFeedTests(unittest.TestCase):
    def test_parses_only_github_https_entries(self) -> None:
        xml = b'''<?xml version="1.0" encoding="utf-8"?>
        <feed xmlns="http://www.w3.org/2005/Atom">
          <entry><title>Updated README</title><link rel="alternate" href="https://github.com/mehrdadmb2/mehrdadmb2/commit/abc"/><updated>2026-12-20T10:30:00Z</updated></entry>
          <entry><title>Unsafe external</title><link rel="alternate" href="https://example.com/post"/><updated>2026-12-19T10:30:00Z</updated></entry>
        </feed>'''
        entries = parse_atom_feed(xml, limit=6)
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["title"], "Updated README")
        self.assertEqual(entries[0]["date"], "2026-12-20")
        self.assertIn("[Updated README]", render_feed(entries))

    def test_escapes_markdown_title_delimiters(self) -> None:
        xml = b'''<feed xmlns="http://www.w3.org/2005/Atom"><entry>
        <title>Patch [main] branch</title><link href="https://github.com/mehrdadmb2/repo"/>
        </entry></feed>'''
        entries = parse_atom_feed(xml)
        self.assertEqual(entries[0]["title"], r"Patch \[main\] branch")

    def test_replaces_only_the_marked_region(self) -> None:
        text = "before\n<!-- BLOG-POST-LIST:START -->\nold\n<!-- BLOG-POST-LIST:END -->\nafter"
        result = replace_blog_section(text, "- [new](https://github.com/mehrdadmb2)")
        self.assertTrue(result.startswith("before\n"))
        self.assertTrue(result.endswith("\nafter"))
        self.assertIn("[new]", result)
        self.assertNotIn("old", result)


if __name__ == "__main__":
    unittest.main()
