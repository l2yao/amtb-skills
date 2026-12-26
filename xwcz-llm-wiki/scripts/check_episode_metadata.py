#!/usr/bin/env python3
"""Check the first-line metadata of XWCZ raw episode files.

Every raw transcript under doc/影音/ starts with a metadata line in the
form (fields separated by full-width spaces U+3000):

    題目　　（共N集｜第N集）　　YYYY-MM-DD　　檔名：CODE

Examples from the live corpus:
    會聽話、聽懂話　　（共1集｜第1集）　　2020-03-30　　檔名：15-003-0001
    再談弟子規第一講 入則孝—孝，是一切教育的起點　　（共38集｜第1集）　　2026-05-01　　檔名：16-058-0001

Checks per file:
  - the file exists and is readable UTF-8
  - the file is not empty and its first line is not blank
  - the first line matches the metadata format above
  - the episode number does not exceed the total (第N集 <= 共N集)
  - the date is a real calendar date (YYYY-MM-DD)
  - the 檔名 code matches the file's own name (minus .md)

Usage:
    check_episode_metadata.py FILE [FILE ...]
    check_episode_metadata.py doc/影音/再談弟子規/再談弟子規/*.md

Prints one verdict line per file and exits 0 only if every file passes.
Python 3.10+ stdlib only.
"""

import argparse
import datetime
import os
import re
import sys

# Full-width space U+3000 separates the fields; one or more is accepted.
_METADATA_RE = re.compile(
    r"^(?P<title>.+?)\u3000+"
    r"（共(?P<total>\d+)集｜第(?P<episode>\d+)集）\u3000+"
    r"(?P<date>\d{4}-\d{2}-\d{2})\u3000+"
    r"檔名：(?P<code>[A-Za-z0-9]+-\d+-\d+)$"
)

# Alert text that download.py leaves in place of a missing transcript.
ALERT_MARKERS = ("無檔案", "沒有權限")


def check_file(path):
    """Return (ok, message) for one file."""
    if not os.path.exists(path):
        return False, "file does not exist"
    if not os.path.isfile(path):
        return False, "not a regular file"
    try:
        with open(path, encoding="utf-8") as fh:
            first_line = fh.readline()
    except UnicodeDecodeError:
        return False, "not valid UTF-8"
    except OSError as exc:
        return False, "cannot read file: %s" % exc

    if first_line == "":
        return False, "empty file (no first line)"
    line = first_line.rstrip("\r\n")
    if not line.strip():
        return False, "first line is blank"

    for marker in ALERT_MARKERS:
        if marker in line:
            return False, "first line holds a '%s' alert, not a transcript" % marker

    match = _METADATA_RE.match(line)
    if not match:
        return False, (
            "first line does not match "
            "'題目 （共N集｜第N集） 日期 檔名：CODE': %r" % line
        )

    total = int(match.group("total"))
    episode = int(match.group("episode"))
    if episode < 1:
        return False, "episode number is 0 (第0集)"
    if episode > total:
        return False, "episode %d exceeds total %d" % (episode, total)

    try:
        datetime.date.fromisoformat(match.group("date"))
    except ValueError:
        return False, "date is not a real calendar date: %s" % match.group("date")

    code = match.group("code")
    stem = os.path.splitext(os.path.basename(path))[0]
    if stem != code:
        return False, "檔名 code %s does not match file name %s" % (code, stem)

    return True, "title=%r total=%d episode=%d date=%s code=%s" % (
        match.group("title"),
        total,
        episode,
        match.group("date"),
        code,
    )


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Verify the first-line metadata of XWCZ episode .md files."
    )
    parser.add_argument(
        "files",
        metavar="FILE",
        nargs="+",
        help="episode .md file(s) to check",
    )
    args = parser.parse_args(argv)

    failures = 0
    for path in args.files:
        ok, message = check_file(path)
        if ok:
            print("OK   %s: %s" % (path, message))
        else:
            failures += 1
            print("FAIL %s: %s" % (path, message), file=sys.stderr)
    if failures:
        print("%d of %d file(s) failed" % (failures, len(args.files)), file=sys.stderr)
        return 1
    print("all %d file(s) passed" % len(args.files))
    return 0


if __name__ == "__main__":
    sys.exit(main())
