# AMTB wiki weekly sync — <BRANCH>

Branch: `sync-<YYYY-MM-DD>`
Closes: n/a (routine weekly sync; no issue)

## Summary

Weekly sync of the AMTB raw corpus from amtb.tw for the week of
<YYYY-MM-DD>.

- Catalog: <OLD> → <NEW> episodes (<SERIES COUNT> series)
- Manifest: <OLD> → <NEW> pages

## New episodes ingested

| Series | Episodes | Titles / notes |
| ------ | -------- | -------------- |
| <CODE> <TITLE> | <RANGE> | <e.g. 0804 讀經比什麼都重要> |
| <CODE> <TITLE> | <RANGE> | |

- Source page(s) updated: <PAGE LINKS>
- Manifest counts updated for the series above.

## Skipped (not counted, not pushed)

| Series | Episodes | Reason |
| ------ | -------- | ------ |
| <CODE> | <RANGE> | 128-byte 「無檔案或沒有權限」 alert pages |
| <CODE> | <RANGE> | empty / no-transcript files |

Skips are recorded in `wiki/log.md` only, per the Oct 27, 2026
decision. No stub pages were pushed for these episodes.

## Not ingested

- <SERIES / EPISODES> — <reason, e.g. new series awaiting human review;
  episodes arrived as stubs with no transcript yet>
- `.pdf` files for the new episodes stay local-only (connector rejects
  non-UTF-8 content) and are not part of this pull request.

## Verification

- Catalog count checked against the amtb.tw episode list; highest
  episode number listed: <NUMBER>.
- First lines of new `.md` files spot-checked (title, episode count,
  date, place, file name).
- `scripts/check_stubs.py` run on the new files; flagged files are
  listed under Skipped above.
- Catalog diff inspected for reordering and timestamp noise; no old
  episode changed or disappeared.
- Pull request file list verified against the local change set
  (<ADDED> added, <MODIFIED> modified, <DELETED> deleted).

## Merge

Please merge when reviewed. Do not auto-merge; the sync branch is
created from current main only after the previous sync pull request
merges.
