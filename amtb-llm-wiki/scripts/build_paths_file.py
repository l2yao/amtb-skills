#!/usr/bin/env python3
"""Build the NUL-delimited paths file for the GitHub push-files CLI.

Reads the local change set of a git repository and writes the file paths
as NUL-delimited entries WITH a trailing NUL. A missing trailing NUL makes
push-files fail, so this script always appends one.

Default mode lists tracked modifications against a base ref
(`git diff --name-only -z`). Use --status to also include untracked files
(`git status --porcelain -z`), which is what a sync run needs when it adds
new transcript files.

Excluded from the output: .pdf files, files that no longer exist on disk
(deleted files cannot be pushed), and files that are not valid UTF-8
(push-files rejects non-UTF-8 content). The snapshot limits are enforced:
at most 2000 files and 16 MiB total. Above 4 MiB a warning is printed,
because very large snapshots have failed with HTTP 413 in practice;
split the change set into smaller chunks in that case.

Usage:
    build_paths_file.py --repo-dir ~/workspace/xwcz --output /tmp/paths.txt
    build_paths_file.py --repo-dir ~/workspace/xwcz --output /tmp/paths.txt --status
    build_paths_file.py --repo-dir ~/workspace/xwcz --output /tmp/paths.txt --base origin/main
"""

import argparse
import os
import subprocess
import sys

MAX_FILES = 2000
MAX_BYTES = 16 * 1024 * 1024
WARN_BYTES = 4 * 1024 * 1024


def run_git(repo_dir, args):
    cmd = ["git", "-c", "core.quotepath=false"] + args
    try:
        result = subprocess.run(cmd, cwd=repo_dir, capture_output=True)
    except FileNotFoundError:
        print("error: git is not installed or not on PATH", file=sys.stderr)
        return None
    if result.returncode != 0:
        print(
            "error: command failed in %s: %s" % (repo_dir, " ".join(cmd)),
            file=sys.stderr,
        )
        print(result.stderr.decode("utf-8", "replace").strip(), file=sys.stderr)
        return None
    return result.stdout


def collect_diff(repo_dir, base):
    out = run_git(repo_dir, ["diff", "--name-only", "-z", base])
    if out is None:
        return None
    text = out.decode("utf-8", "surrogateescape")
    return [p for p in text.split("\0") if p]


def collect_status(repo_dir):
    out = run_git(
        repo_dir, ["status", "--porcelain", "-z", "--untracked-files=all"]
    )
    if out is None:
        return None
    text = out.decode("utf-8", "surrogateescape")
    paths = []
    tokens = text.split("\0")
    i = 0
    while i < len(tokens):
        entry = tokens[i]
        i += 1
        if not entry:
            continue
        # Porcelain v1 with -z: "XY <path>". For renames git prints the
        # NEW path first, then the OLD path as a bare token, so keep the
        # token and skip the following old-path token.
        if len(entry) >= 4 and entry[2] == " ":
            status = entry[:2]
            path = entry[3:]
            if "D" in status:
                continue
            if status[0] == "R":
                paths.append(path)
                i += 1  # skip the old-path token that follows
                continue
            paths.append(path)
        else:
            paths.append(entry)
    return paths


def is_utf8(path):
    try:
        with open(path, "rb") as f:
            f.read().decode("utf-8")
        return True
    except (OSError, UnicodeDecodeError):
        return False


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Build a NUL-delimited paths file for github push-files."
    )
    parser.add_argument(
        "--repo-dir",
        default=".",
        help="git repository to read the change set from (default: current directory)",
    )
    parser.add_argument(
        "--output",
        required=True,
        help="where to write the NUL-delimited paths file",
    )
    parser.add_argument(
        "--status",
        action="store_true",
        help="use git status (includes untracked files) instead of git diff",
    )
    parser.add_argument(
        "--base",
        default="HEAD",
        help="base ref for diff mode (default: HEAD; ignored with --status)",
    )
    args = parser.parse_args(argv)

    repo_dir = os.path.abspath(args.repo_dir)
    if not os.path.isdir(os.path.join(repo_dir, ".git")):
        print("error: %s is not a git repository" % repo_dir, file=sys.stderr)
        return 2

    if args.status:
        raw = collect_status(repo_dir)
    else:
        raw = collect_diff(repo_dir, args.base)
    if raw is None:
        return 2

    kept = []
    skipped_pdf = []
    skipped_missing = []
    skipped_binary = []
    for path in raw:
        full = os.path.join(repo_dir, path)
        if path.lower().endswith(".pdf"):
            skipped_pdf.append(path)
        elif not os.path.isfile(full):
            skipped_missing.append(path)
        elif not is_utf8(full):
            skipped_binary.append(path)
        else:
            kept.append(path)

    if not kept:
        print(
            "error: no pushable files in the change set "
            "(%d raw entries, all excluded)" % len(raw),
            file=sys.stderr,
        )
        return 2

    if len(kept) > MAX_FILES:
        print(
            "error: %d files exceeds the push-files limit of %d files; "
            "split the change set into smaller chunks" % (len(kept), MAX_FILES),
            file=sys.stderr,
        )
        return 2

    total_bytes = sum(
        os.path.getsize(os.path.join(repo_dir, p)) for p in kept
    )
    if total_bytes > MAX_BYTES:
        print(
            "error: total size %d bytes exceeds the push-files limit of "
            "%d bytes; split the change set into smaller chunks"
            % (total_bytes, MAX_BYTES),
            file=sys.stderr,
        )
        return 2

    data = "\0".join(kept) + "\0"
    try:
        with open(args.output, "wb") as f:
            f.write(data.encode("utf-8", "surrogateescape"))
    except OSError as e:
        print("error: cannot write %s: %s" % (args.output, e), file=sys.stderr)
        return 2

    for label, items in (
        ("skipped .pdf", skipped_pdf),
        ("skipped missing", skipped_missing),
        ("skipped non-UTF-8", skipped_binary),
    ):
        for path in items:
            print("warning: %s: %s" % (label, path), file=sys.stderr)
    if total_bytes > WARN_BYTES:
        print(
            "warning: total size %d bytes is above 4 MiB; "
            "consider splitting into smaller chunks" % total_bytes,
            file=sys.stderr,
        )
    print(
        "wrote %d paths (%d bytes) to %s" % (len(kept), total_bytes, args.output)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
