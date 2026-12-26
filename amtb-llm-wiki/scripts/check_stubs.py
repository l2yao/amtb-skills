#!/usr/bin/env python3
"""Flag stub episode files in the AMTB raw corpus.

A downloaded episode file is a *stub*, not a real episode, when it is
empty, when it is the site's 128-byte "no file or no permission" alert
page, or when its text is a one-line "no transcript" notice. Skipped
episodes are recorded in the sync log only: never counted, never pushed,
never written into a wiki page, table, or manifest.

Verdicts, one per file:
  ok            real content (non-empty, not an alert, not a no-transcript note)
  empty         zero bytes, or whitespace only
  alert         the 128-byte "無檔案或沒有權限" alert page
  no-transcript a single line reading "無文字稿" (with optional whitespace)

Alert check: the alert page served by amtb.tw is exactly 128 bytes and
its body contains "無檔案或沒有權限". This was verified against a real
example in the clone, e.g. doc/大乘經論/八十華嚴/12-045/0480.doc, whose
128 bytes are a JavaScript alert('無檔案或沒有權限,按確定返回!').
Both conditions (size 128 AND the phrase) are required, so a genuine
128-byte transcript that happens to mention the phrase in another
context is not flagged on size alone.

Exit status is 0 when every file is ok, 1 when any file is flagged,
2 on a usage error (no files given, or a path that cannot be read).

Usage:
    check_stubs.py FILE [FILE ...]
    check_stubs.py doc/大乘經論/八十華嚴/12-045/0961.doc doc/...
"""

import argparse
import os
import sys

ALERT_SIZE = 128
ALERT_PHRASE = "無檔案或沒有權限"
NO_TRANSCRIPT_LINE = "無文字稿"


def check_file(path):
    """Return (verdict, detail) for one file path."""
    if not os.path.exists(path):
        return ("error", "file does not exist")
    if not os.path.isfile(path):
        return ("error", "not a regular file")
    try:
        with open(path, "rb") as f:
            data = f.read()
    except OSError as e:
        return ("error", "cannot read: %s" % e)
    if len(data) == 0:
        return ("empty", "zero bytes")
    if len(data) == ALERT_SIZE:
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            return ("ok", "128 bytes but not UTF-8, cannot be the alert page")
        if ALERT_PHRASE in text:
            return ("alert", '128-byte "無檔案或沒有權限" alert page')
        return ("ok", "128 bytes but not the alert page")
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        # A binary .doc/.pdf the script cannot decode is not a stub it
        # can judge; leave it to the human rather than flagging it.
        return ("ok", "not UTF-8, cannot judge; left for manual check")
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        return ("empty", "whitespace only")
    if len(lines) == 1 and lines[0] == NO_TRANSCRIPT_LINE:
        return ("no-transcript", 'single line "無文字稿"')
    return ("ok", "%d non-empty lines" % len(lines))


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Flag stub episode files (empty, alert page, "
        "or no-transcript notice) in the AMTB corpus."
    )
    parser.add_argument(
        "files",
        nargs="+",
        help="episode files to check (.md, .doc, or .pdf)",
    )
    args = parser.parse_args(argv)

    flagged = 0
    errors = 0
    for path in args.files:
        verdict, detail = check_file(path)
        print("%s\t%s\t%s" % (verdict, path, detail))
        if verdict in ("empty", "alert", "no-transcript"):
            flagged += 1
        elif verdict == "error":
            errors += 1

    if errors:
        print(
            "error: %d file(s) could not be read; fix the paths and re-run"
            % errors,
            file=sys.stderr,
        )
        return 2
    if flagged:
        print("%d of %d file(s) flagged as stubs" % (flagged, len(args.files)))
        return 1
    print("all %d file(s) ok" % len(args.files))
    return 0


if __name__ == "__main__":
    sys.exit(main())
