from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import commit_generated  # noqa: E402


class CommitGeneratedTests(unittest.TestCase):
    def test_accepts_repository_relative_file(self) -> None:
        self.assertEqual(commit_generated.safe_repo_path("assets/live-dashboard.svg"), "assets/live-dashboard.svg")

    def test_normalizes_windows_separators(self) -> None:
        self.assertEqual(commit_generated.safe_repo_path(r"assets\\snake.svg"), "assets/snake.svg")

    def test_rejects_absolute_path(self) -> None:
        with self.assertRaises(ValueError):
            commit_generated.safe_repo_path("/tmp/generated.svg")

    def test_rejects_parent_directory_traversal(self) -> None:
        with self.assertRaises(ValueError):
            commit_generated.safe_repo_path("../../README.md")


if __name__ == "__main__":
    unittest.main()
