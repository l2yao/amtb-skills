#!/usr/bin/env python3
"""Count stub vs real transcript pages in a xiuliuhe doc/ tree.

A stub page is an episode with no transcript upstream: its metadata first
line is followed by a body that is just the word "暂无" (plain text, or
"<p>暂无</p>" in the HTML-rendered form). A real transcript page has any
other body text. Empty files and files that cannot be read are reported
separately and are not counted as stubs or real pages.

Usage:
    count_stubs.py [--doc-dir ~/workspace/xiuliuhe/doc]

The default doc dir is ~/workspace/xiuliuhe/doc. Prints one row per album
folder (category/album) plus a total, and exits 0. A missing doc dir or a
file that cannot be read produces a clear message instead of a crash.
"""

import argparse
import os
import sys

DEFAULT_DOC_DIR = os.path.expanduser("~/workspace/xiuliuhe/doc")

STUB_BODIES = {"暂无", "<p>暂无</p>"}


def classify(path):
    """Return 'stub', 'real', 'empty', or 'unreadable' for one .md file."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
    except (OSError, UnicodeDecodeError) as e:
        print("warning: cannot read %s: %s" % (path, e), file=sys.stderr)
        return "unreadable"
    lines = text.splitlines()
    if not lines:
        return "empty"
    # First line is metadata; everything after it is the body.
    body = "\n".join(lines[1:]).strip()
    if not body:
        return "empty"
    if body in STUB_BODIES:
        return "stub"
    return "real"


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Count stub vs real transcript pages in a xiuliuhe doc/ tree."
    )
    parser.add_argument(
        "--doc-dir",
        default=DEFAULT_DOC_DIR,
        help="doc/ tree to scan (default: %(default)s)",
    )
    args = parser.parse_args(argv)

    doc_dir = os.path.abspath(os.path.expanduser(args.doc_dir))
    if not os.path.isdir(doc_dir):
        print("error: doc dir not found: %s" % doc_dir, file=sys.stderr)
        return 2

    # Album key: the path relative to doc/, up to the album folder
    # (doc/影音/<类别>/<相簿>/NUM.md -> "<类别>/<相簿>").
    per_album = {}
    totals = {"stub": 0, "real": 0, "empty": 0, "unreadable": 0}
    for root, _dirs, files in os.walk(doc_dir):
        for name in sorted(files):
            if not name.lower().endswith(".md"):
                continue
            path = os.path.join(root, name)
            rel = os.path.relpath(path, doc_dir)
            parts = rel.split(os.sep)
            album = "/".join(parts[:-1]) if len(parts) > 1 else "(root)"
            kind = classify(path)
            totals[kind] += 1
            row = per_album.setdefault(
                album, {"stub": 0, "real": 0, "empty": 0, "unreadable": 0}
            )
            row[kind] += 1

    width = max((len(a) for a in per_album), default=5)
    print("%-*s  %5s  %5s  %5s  %5s" % (width, "album", "stub", "real", "empty", "unread."))
    print("%s  %5s  %5s  %5s  %5s" % ("-" * width, "-----", "-----", "-----", "-----"))
    for album in sorted(per_album):
        row = per_album[album]
        print(
            "%-*s  %5d  %5d  %5d  %5d"
            % (width, album, row["stub"], row["real"], row["empty"], row["unreadable"])
        )
    print("%s  %5s  %5s  %5s  %5s" % ("-" * width, "-----", "-----", "-----", "-----"))
    print(
        "%-*s  %5d  %5d  %5d  %5d"
        % (
            width,
            "TOTAL",
            totals["stub"],
            totals["real"],
            totals["empty"],
            totals["unreadable"],
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
