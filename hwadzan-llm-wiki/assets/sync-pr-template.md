# Weekly sync PR body template

Fill in every placeholder. Delete a section only when it is genuinely
empty that week (e.g. no new series); never invent counts — take them from
the catalog diff and the manifest before opening the PR.

## Weekly sync YYYY-MM-DD

Catalog: <OLD_SERIES> → <NEW_SERIES> series / <OLD_EPS> → <NEW_EPS> episodes
Manifest: <OLD_MANIFEST_SERIES>/<OLD_MANIFEST_PAGES> → <NEW_MANIFEST_SERIES>/<NEW_MANIFEST_PAGES>

### New transcripts (<N>)

- <SERIES_CODE> <EPISODE_RANGE> — <TITLE_IF_KNOWN> (real transcript)
- <SERIES_CODE> <EPISODE_RANGE> — <TITLE_IF_KNOWN> (real transcript)

### New series (<N>)

- <SERIES_CODE>《<TITLE>》 (<N> real episodes)
  - No source page in this PR — summary and key teachings belong to the
    separate human-reviewed ingest workflow.

### Skipped episodes (<N>)

- <SERIES_CODE> <EPISODE_RANGE> — <REASON: 128-byte alert page / 無文字稿 / video-only, txt=0>
- Skipped episodes are recorded in wiki/log.md only and excluded from
  wiki pages, tables, manifests and category counts.

### Not ingested

- <SERIES_CODE> <EPISODE_RANGE> — <REASON, e.g. arrived as stubs / no transcript yet>
- <SERIES_CODE> — <REASON, e.g. new series with no source page yet>

### .pdf gap

<N> new .pdf file(s) stay local-only — the connector rejects non-UTF-8
content, so they cannot be pushed; their reference links are left empty
until another upload route exists. Total unpushed .pdf now ~<TOTAL>.

### Notes

- Category/topic page series counts are not updated in a sync; that
  staleness is noted in log.md and here.
- <ANY PRE-EXISTING ANOMALY FLAGGED BUT LEFT UNTOUCHED, e.g. duplicate
  transcripts under different titles>
