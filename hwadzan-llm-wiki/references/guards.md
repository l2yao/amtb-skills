# Download guards (from wiki/tools/download.py)

Copy these values verbatim from `wiki/tools/download.py` in the hwadzan
clone. Never retype them from memory, and never remove them: the upstream
catalog inflates episode counts with alert stubs and cross-lists series
that belong to another repo.

## Stale copies warning

Older `download.py` and `fetch.py` copies sit at the inner directory root
(`hwadzan/download.py`, `hwadzan/fetch.py`). They differ from the copies
under `wiki/tools/` and **lack all of the guards below**. The root
`fetch.py` also pulls the catalog without `scope=hwadzan`, which returns
the 淨空 catalog instead. Always run the `wiki/tools/` copies only.

## EXCLUDED_AMTB_SERIES

Series hosted in the AMTB repo (github.com/l2yao/amtb) — do not download
them here even though the hwadzan catalog cross-lists them. Verified
2026-11-05 against amtb/amtb/doc.

```
EXCLUDED_AMTB_SERIES = {'02-039', '02-041', '25-156'}
```

## VERIFIED_LAST_EPISODE

Verified last real episode per series (probed on ft.amtb.cn 2026-11-05).
The catalog `numbers` field is inflated by alert stubs past these points,
so the download loop caps here instead of fetching known stubs.

- WD19-036 re-probed 2026-12-01 after the catalog grew 116 -> 120: real
  eps 109-112 and 117-119 exist; 113-116 and 120 are alert stubs.
- 2026-12-14: catalog 120 -> 121, ep 0121 probed alert stub; cap 121,
  skip 121.
- WD32-072 2026-12-14: catalog 218 -> 221; eps 0219-0220 real, 0221
  alert stub.

```
VERIFIED_LAST_EPISODE = {'WD20-064': 800, 'WD29-003': 784, 'WD29-006': 210, 'WD19-036': 121, 'WD32-072': 221}
```

## SKIP_EPISODES

Episodes verified empty — do not re-download them on later syncs.
Re-check upstream before lifting any entry.

- Alert stubs (128-byte script page): 55-217/0072, WD03-004/0001.
- "無文字稿" (source returns a one-line no-transcript page): 62-348/0002,
  62-348/0003, 62-348/0004, WD29-006/0163.
- WD19-036/0113-0116, 0120: alert stubs, probed 2026-12-01.
- 68-003/0010-0100: alert stubs, probed 2026-12-01 (only 0001-0009 real).
- WD15-008/0143: alert stub, probed 2026-12-01.
- WD19-036/0121, WD32-072/0221: alert stubs, probed 2026-12-14.

```
SKIP_EPISODES = {'55-217': {72}, 'WD03-004': {1}, '62-348': {2, 3, 4}, 'WD29-006': {163}, 'WD19-036': {113, 114, 115, 116, 120, 121}, 'WD15-008': {143}, '68-003': set(range(10, 101)), 'WD32-072': {221}}
```

## CANONICAL_OVERRIDE

Series the upstream catalog moved to a new topic (Nov 2026 catalog) —
the wiki keeps the original folder because the source pages, topic pages
and concept links all point there. A later decision to follow the move
would be a large rename PR; until then downloads go to the original
folder.

```
CANONICAL_OVERRIDE = {
    'WD32-072': ('法音宣流', '開示講話'),   # catalog now: 三時繫念功德利益
    'WD20-065': ('儒釋道經典', '因果教育'),  # catalog now: 法音宣流/淨土念佛
    '56-053': ('弘法活動', '活動紀實'),    # catalog now: 儒釋道文化/其他講演者
}
```
