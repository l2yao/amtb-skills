# Weekly sync — <YYYY-MM-DD>

## Counts

- Catalog: <OLD_ALBUMS> albums / <OLD_EPS> episodes → <NEW_ALBUMS> albums / <NEW_EPS> episodes (<+N> new)
- Manifest: <OLD_MANIFEST_ALBUMS> albums / <OLD_MANIFEST_EPS> episodes → <NEW_MANIFEST_ALBUMS> albums / <NEW_MANIFEST_EPS> episodes
- Stub pages: <STUB_COUNT> of <TOTAL_DOC_FILES> doc files are stubs (<REAL_COUNT> hold real text)

## New albums / episodes

- <ALBUM_TITLE> (<SERIES_CODE>): <OLD_COUNT> → <NEW_COUNT> episodes — <note, e.g. new episode numbers and dates>
- <ALBUM_TITLE> (<SERIES_CODE>): new album, <N> episodes — <note, e.g. source page added with 概要/重点 and full reference table>

## Not ingested

- <ALBUM_TITLE>: <N> episodes, <reason, e.g. zero episodes after junk filtering / no transcript upstream — stubs kept per convention / skipped alert pages, not counted>

## Notes

- <anomaly flagged, untouched — e.g. duplicate transcript bodies under different titles/dates>
- <catalog date placeholder noted — e.g. catalog dates are 1970-01-01; real dates taken from transcript body headers>

## Verification

- New counts checked against the source site episode list; highest episode number confirmed.
- `git status` under `doc/` shows only the expected new files.
- Stub sweep run (`scripts/count_stubs.py`); no unexpected empty or alert files.
