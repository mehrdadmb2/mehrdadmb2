#!/usr/bin/env python3
"""Validate README links, vector assets and profile GitHub Actions contracts."""
from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
HTML_REF = re.compile(r"\b(?:src|srcset|href)\s*=\s*[\"']([^\"']+)[\"']", re.IGNORECASE)
MARKDOWN_REF = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
ACTION_REF = re.compile(r"^\s*uses:\s*[^\s#]+@([^\s#]+)", re.MULTILINE)
BLOG_START = "<!-- BLOG-POST-LIST:START -->"
BLOG_END = "<!-- BLOG-POST-LIST:END -->"
MOVIE_START = "<!-- FEATURED-MOVIES:START -->"
MOVIE_END = "<!-- FEATURED-MOVIES:END -->"
WRITER_GROUPS = {
    ".github/workflows/featured-movies.yml": "group: profile-readme-writer-${{ github.ref }}",
    ".github/workflows/live-profile-data.yml": "group: profile-live-writer-${{ github.ref }}",
    ".github/workflows/metrics.yml": "group: profile-metrics-writer-${{ github.ref }}",
    ".github/workflows/snake.yml": "group: profile-snake-writer-${{ github.ref }}",
}


def validate_marker_pair(text: str, start: str, end: str, label: str, errors: list[str]) -> None:
    if text.count(start) != 1 or text.count(end) != 1:
        errors.append(f"README must contain exactly one start and end marker for {label}.")
    elif text.index(start) >= text.index(end):
        errors.append(f"README {label} markers are out of order.")


def check_reference(reference: str, errors: list[str]) -> None:
    value = reference.strip().split()[0].strip("<>")
    if not value or value.startswith(("#", "https://", "http://", "mailto:", "tel:", "data:", "//")):
        return
    parsed = urlsplit(value)
    if parsed.scheme or not parsed.path:
        return
    local_path = unquote(parsed.path)
    candidate = (ROOT / local_path.lstrip("/")).resolve()
    try:
        candidate.relative_to(ROOT.resolve())
    except ValueError:
        errors.append(f"Reference escapes repository root: {reference}")
        return
    if not candidate.is_file():
        errors.append(f"Missing local README asset: {reference}")


def validate_workflows(errors: list[str]) -> None:
    for relative, concurrency_group in WRITER_GROUPS.items():
        path = ROOT / relative
        if not path.is_file():
            errors.append(f"Missing writer workflow: {relative}")
            continue
        text = path.read_text(encoding="utf-8")
        if concurrency_group not in text or "cancel-in-progress: false" not in text:
            errors.append(f"Writer workflow is missing its resource-scoped, non-cancelling concurrency lock: {relative}")
        for action_sha in ACTION_REF.findall(text):
            if not re.fullmatch(r"[0-9a-f]{40}", action_sha):
                errors.append(f"Unpinned or invalid action reference in {relative}: {action_sha}")

    snake_path = ROOT / ".github/workflows/snake.yml"
    if snake_path.is_file():
        snake = snake_path.read_text(encoding="utf-8")
        if not re.search(r"Platane/snk@[0-9a-f]{40}", snake):
            errors.append("Snake workflow must pin Platane/snk to a full 40-character commit SHA.")
        if "METRICS_TOKEN" in snake:
            errors.append("Snake workflow must use github.token, not METRICS_TOKEN.")
        if "assets/snake.svg?palette=github-light" not in snake or "assets/snake-dark.svg?palette=github-dark" not in snake:
            errors.append("Snake workflow must generate both light and dark theme outputs.")


def main() -> int:
    errors: list[str] = []
    if not README.is_file():
        print("FAIL: README.md is missing")
        return 1

    readme = README.read_text(encoding="utf-8")
    validate_marker_pair(readme, BLOG_START, BLOG_END, "activity feed", errors)
    validate_marker_pair(readme, MOVIE_START, MOVIE_END, "featured movie shelf", errors)

    references = HTML_REF.findall(readme) + MARKDOWN_REF.findall(readme)
    for reference in references:
        check_reference(reference, errors)

    svg_files = sorted(
        path for path in ROOT.rglob("*.svg")
        if not any(part.startswith(".") for part in path.relative_to(ROOT).parts)
    )
    for svg_path in svg_files:
        try:
            tree = ET.parse(svg_path)
            root = tree.getroot()
            relative = svg_path.relative_to(ROOT)
            if root.tag.split("}")[-1] != "svg":
                errors.append(f"SVG root element is not <svg>: {relative}")
            # Third-party Metrics outputs are kept untouched; enforce pure SVG
            # on the custom artwork and live assets generated in this package.
            if relative.parts[0] == "assets" and root.find(".//{http://www.w3.org/2000/svg}foreignObject") is not None:
                errors.append(f"SVG uses foreignObject, which is not reliably rendered in GitHub README: {relative}")
        except (ET.ParseError, OSError) as exc:
            errors.append(f"Invalid SVG {svg_path.relative_to(ROOT)}: {exc}")

    required = (
        "assets/banner.svg", "assets/status.svg", "assets/stack.svg", "assets/footer.svg",
        "assets/logo.svg", "assets/live-dashboard.svg", "assets/snake.svg", "assets/snake-dark.svg",
        "assets/cards/arzpulse.svg", "assets/cards/pysmarthome-pc.svg",
        "assets/cards/nodeforge.svg", "assets/cards/shiraz-atlas.svg",
        "assets/cards/github-page-insights.svg", "assets/cards/omniroute-manager.svg",
        "assets/cards/dual-ping-monitor.svg", "assets/cards/imdb-showcase.svg",
        "scripts/check_profile.py", "scripts/commit_generated.py", "scripts/generate_live_profile.py",
        "scripts/generate_visual_assets.py", "scripts/refresh_blog_feed.py",
        "tests/test_commit_generated.py", "tests/test_profile_generator.py", "tests/test_refresh_blog_feed.py",
        ".github/workflows/featured-movies.yml", ".github/workflows/live-profile-data.yml",
        ".github/workflows/metrics.yml",
        ".github/workflows/profile-health.yml", ".github/workflows/snake.yml",
    )
    for relative in required:
        if not (ROOT / relative).is_file():
            errors.append(f"Required profile file is missing: {relative}")

    validate_workflows(errors)

    if "profile README views" not in readme and "GitHub profile views" not in readme:
        errors.append("README should clarify the distinction between connected-site analytics and GitHub profile views.")
    required_project_names = (
        "github-page-insights", "NodeForge", "Shiraz Atlas", "RepoForge", "Windows Network Repair",
    )
    missing_projects = [name for name in required_project_names if name not in readme]
    if missing_projects:
        errors.append("README is missing project descriptions: " + ", ".join(missing_projects))

    if errors:
        print("PROFILE HEALTH CHECK FAILED")
        for error in errors:
            print(f" - {error}")
        return 1

    print(
        f"PROFILE HEALTH CHECK PASSED — {len(svg_files)} SVG files parsed; "
        f"{len(references)} README references inspected; {len(WRITER_GROUPS)} writer workflows checked."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
