#!/usr/bin/env python3
"""Commit generated profile files and push safely with bounded rebase retries.

Each generated-resource workflow has its own concurrency lock. This helper
adds a second layer of protection against the branch advancing between checkout
and push. It never force-pushes.
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
import time
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
BOT_NAME = "github-actions[bot]"
BOT_EMAIL = "41898282+github-actions[bot]@users.noreply.github.com"


class GitCommandError(RuntimeError):
    pass


def git(*args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        text=True,
        encoding="utf-8",
        errors="replace",
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if check and result.returncode != 0:
        joined = " ".join(args)
        detail = (result.stderr or result.stdout).strip()
        raise GitCommandError(f"git {joined} failed ({result.returncode}): {detail}")
    return result


def safe_repo_path(value: str) -> str:
    normalized = value.replace("\\", "/").strip()
    path = PurePosixPath(normalized)
    if path.is_absolute() or ".." in path.parts or not normalized or normalized in (".", ""):
        raise ValueError(f"Unsafe repository-relative path: {value!r}")
    return path.as_posix()


def push_commit(branch: str, attempts: int) -> None:
    remote_ref = f"refs/remotes/origin/{branch}"
    branch_ref = f"+refs/heads/{branch}:{remote_ref}"

    for attempt in range(1, attempts + 1):
        try:
            git("fetch", "--no-tags", "origin", branch_ref)
            git("rebase", remote_ref)
            git("push", "origin", f"HEAD:refs/heads/{branch}")
            print(f"Pushed generated profile files to origin/{branch}.")
            return
        except GitCommandError as exc:
            # A rebase conflict cannot be repaired safely by guessing. Abort it
            # and fail with a useful error so the workflow log shows the files.
            rebase_state = (ROOT / ".git" / "rebase-merge").exists() or (ROOT / ".git" / "rebase-apply").exists()
            if rebase_state:
                git("rebase", "--abort", check=False)
                raise GitCommandError(f"Could not rebase generated changes cleanly: {exc}") from exc
            if attempt >= attempts:
                raise
            delay = min(30, 2 ** attempt)
            print(f"WARN: push attempt {attempt}/{attempts} failed: {exc}", file=sys.stderr)
            print(f"Retrying after {delay}s; no force-push will be attempted.", file=sys.stderr)
            time.sleep(delay)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--message", required=True, help="Commit message for generated content")
    parser.add_argument("--paths", nargs="+", required=True, help="Repository-relative paths to stage")
    parser.add_argument("--attempts", type=int, default=4, help="Bounded fetch/rebase/push attempts")
    args = parser.parse_args()

    try:
        paths = [safe_repo_path(value) for value in args.paths]
        branch = os.environ.get("GITHUB_REF_NAME", "").strip()
        if not branch:
            branch = git("branch", "--show-current").stdout.strip()
        if not branch or branch in ("HEAD", ""):
            raise ValueError("Unable to determine the target branch. Set GITHUB_REF_NAME.")
        if args.attempts < 1 or args.attempts > 8:
            raise ValueError("--attempts must be between 1 and 8.")
        if not (ROOT / ".git").exists():
            raise ValueError("This script must run inside a Git checkout.")

        git("add", "-A", "--", *paths)
        if git("diff", "--cached", "--quiet", check=False).returncode == 0:
            print("No generated profile changes to commit.")
            return 0

        git("config", "user.name", BOT_NAME)
        git("config", "user.email", BOT_EMAIL)
        git("commit", "-m", args.message)
        push_commit(branch, args.attempts)
        return 0
    except (ValueError, GitCommandError, OSError) as exc:
        print(f"ERROR: generated content was not published: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
