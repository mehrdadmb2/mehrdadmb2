#!/usr/bin/env python3
"""Refresh the README activity list from the GitHub owner's public Atom feed."""
from __future__ import annotations

import argparse
import datetime as dt
import html
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlsplit

from generate_live_profile import fetch_bytes

ROOT = Path(__file__).resolve().parents[1]
README_PATH = ROOT / "README.md"
FEED_URL = "https://github.com/mehrdadmb2.atom"
START = "<!-- BLOG-POST-LIST:START -->"
END = "<!-- BLOG-POST-LIST:END -->"
ATOM_NS = "http://www.w3.org/2005/Atom"


def parse_atom_feed(payload: bytes, limit: int = 6) -> list[dict[str, str]]:
    root = ET.fromstring(payload)
    entries: list[dict[str, str]] = []
    for entry in root.findall(f".//{{{ATOM_NS}}}entry"):
        title = " ".join((entry.findtext(f"{{{ATOM_NS}}}title") or "").split())
        if not title:
            continue

        href = ""
        for link in entry.findall(f"{{{ATOM_NS}}}link"):
            rel = link.attrib.get("rel", "alternate")
            candidate = link.attrib.get("href", "").strip()
            parsed = urlsplit(candidate)
            if rel == "alternate" and parsed.scheme == "https" and parsed.hostname == "github.com":
                href = candidate
                break
        if not href:
            continue

        raw_date = entry.findtext(f"{{{ATOM_NS}}}updated") or entry.findtext(f"{{{ATOM_NS}}}published") or ""
        date_label = ""
        if raw_date:
            try:
                value = dt.datetime.fromisoformat(raw_date.replace("Z", "+00:00"))
                date_label = value.date().isoformat()
            except ValueError:
                date_label = ""

        # Avoid Markdown formatting injection from untrusted feed titles.
        title = re.sub(r"[\r\n\t]+", " ", title).replace("\\", "\\\\")
        title = title.replace("[", "\\[").replace("]", "\\]")
        entries.append({"title": title[:180], "url": href, "date": date_label})
        if len(entries) >= max(1, limit):
            break
    return entries


def render_feed(entries: list[dict[str, str]]) -> str:
    if not entries:
        raise ValueError("The public Atom feed contains no usable GitHub entries.")
    lines = []
    for item in entries:
        date = f" · `{html.escape(item['date'])}`" if item.get("date") else ""
        lines.append(f"- [{item['title']}]({item['url']}){date}")
    return "\n".join(lines)


def replace_blog_section(readme: str, replacement: str) -> str:
    if readme.count(START) != 1 or readme.count(END) != 1:
        raise ValueError("README must contain exactly one BLOG-POST-LIST start and end marker.")
    start = readme.index(START) + len(START)
    end = readme.index(END)
    if start >= end:
        raise ValueError("Blog feed markers are out of order.")
    return readme[:start] + "\n" + replacement.strip() + "\n" + readme[end:]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=6)
    parser.add_argument("--feed-url", default=FEED_URL)
    args = parser.parse_args()
    if not 1 <= args.limit <= 20:
        parser.error("--limit must be between 1 and 20")

    try:
        payload = fetch_bytes(args.feed_url, timeout=25, max_bytes=4 * 1024 * 1024, attempts=3)
        entries = parse_atom_feed(payload, args.limit)
        readme = README_PATH.read_text(encoding="utf-8")
        updated = replace_blog_section(readme, render_feed(entries))
        if updated == readme:
            print("Activity feed unchanged.")
            return 0
        README_PATH.write_text(updated, encoding="utf-8", newline="\n")
        print(f"Updated README activity feed with {len(entries)} entries.")
        return 0
    except (OSError, ValueError, ET.ParseError) as exc:
        print(f"ERROR: activity feed refresh failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
