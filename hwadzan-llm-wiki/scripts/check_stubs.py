#!/usr/bin/env python3
"""Flag stub episodes in downloaded hwadzan transcript files.

The upstream catalog inflates episode counts with stub files that must be
skipped, never counted as real episodes. This script prints one verdict per
file and exits non-zero when any file is flagged.

Verdicts:
    ok            real transcript content (non-empty, not an alert page,
                  not a one-line "no transcript" page)
    empty         zero-byte file, or a file that is empty after decoding
                  (whitespace-only counts as empty)
    alert         a "no file or no permission" alert page: exactly 128 bytes
                  whose content contains the phrase 無檔案或沒有權限.
                  Verified against a real example in the clone
                  (doc/儒釋道文化/其他講演者/56-154/0006.doc, 128 bytes):
                  "<script language='JavaScript' type='text/JavaScript'>"
                  "alert('無檔案或沒有權限,按確定返回!');history.go(-1);</script>"
    no-transcript a single-line page whose only content is 無文字稿
                  (verified real example: 12 bytes, one line, no newline)
    error         the file could not be read (missing, unreadable, or not
                  valid UTF-8); the reason is printed on stderr. Errors
                  also make the exit code non-zero.

Usage:
    check_stubs.py FILE [FILE ...]
    check_stubs.py doc/儒釋道文化/其他講演者/56-154/*.md
"""

import argparse
import os
import sys

ALERT_SIZE = 128
ALERT_PHRASE = "無檔案或沒有權限"
NO_TRANSCRIPT_LINE = "無文字稿"


def check_file(path):
    """Return (verdict, detail). detail is None for ok/empty/alert/no-transcript."""
    try:
        with open(path, "rb") as f:
            data = f.read()
    except FileNotFoundError:
        return "error", "file does not exist"
    except IsADirectoryError:
        return "error", "path is a directory, not a file"
    except PermissionError:
        return "error", "permission denied"
    except OSError as e:
        return "error", "cannot read file: %s" % e

    if len(data) == 0:
        return "empty", None

    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return "error", "not valid UTF-8"

    if len(data) == ALERT_SIZE and ALERT_PHRASE in text:
        return "alert", None

    stripped = text.strip()
    if not stripped:
        return "empty", None

    lines = [line for line in text.splitlines() if line.strip()]
    if len(lines) == 1 and lines[0].strip() == NO_TRANSCRIPT_LINE:
        return "no-transcript", None

    return "ok", None


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Flag stub episodes (empty, alert, or no-transcript files)."
    )
    parser.add_argument(
        "files",
        nargs="+",
        metavar="FILE",
        help="files to check (one verdict printed per file)",
    )
    args = parser.parse_args(argv)

    flagged = 0
    for path in args.files:
        verdict, detail = check_file(path)
        if verdict == "error":
            print("%s: %s (%s)" % (path, verdict, detail), file=sys.stderr)
            flagged += 1
        else:
            print("%s: %s" % (path, verdict))
            if verdict != "ok":
                flagged += 1

    if flagged:
        print(
            "%d of %d file(s) flagged" % (flagged, len(args.files)),
            file=sys.stderr,
        )
        return 1
    print("all %d file(s) ok" % len(args.files))
    return 0


if __name__ == "__main__":
    sys.exit(main())
