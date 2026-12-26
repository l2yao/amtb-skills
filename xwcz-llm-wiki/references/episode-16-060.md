# 16-060 淨業導航 — notes

Album 16-060, 成德法師領眾念佛及開示, is the one series in the wiki whose
upstream has no transcripts. Everything below is specific to this album;
do not generalize it to other series.

## Current status (dated snapshot)

- As of Dec 22, 2026 the series is 248/248 real transcripts in the wiki
  (backfill batches 1–8, PRs #8, #9, #11, #12, #13, #14, #16, #18).
- Upstream reached 250 episodes by Dec 24, 2026 (0249 and 0250 stream;
  0251+ returns 404). Episodes 0249–0250 have no transcripts yet and join
  via the Monday backfill flow.
- Read ~/MEMORY.md and the goal run logs for the current counts before you
  quote any number.

## HLS only

- The mp4 and mp3 links return 404 for every episode in this album, on
  both media hosts. Only the HLS stream plays.
- There are no burned-in subtitles, so transcript verification is
  audio-only.
- The mp4 is 404 on both hosts for all backfilled episodes; the m3u8
  playlist is served on the primary host v.xwcz.org. The backup host
  v2.xwcz.org was 404 across the board on Dec 21–22, 2026, so prefer the
  primary host and verify live before you count on the backup.
- HLS capture is proven (ep 0200, Dec 6, 2026, 720p, no re-encode). If
  ffmpeg capture fails on a proxy-truncated connection, download the
  playlist and .ts segments with requests and remux locally (proven on
  ep 0231, Dec 24, 2026).

## Whisper workflow

- Produce transcripts only through the Whisper verification workflow in
  `~/workspace/custom-skills/whisper_transcript_verification/SKILL.md`.
  Never write a raw draft into doc/ or onto a wiki page.
- Pipeline: HLS capture, small-model draft, medium-model re-transcription,
  paragraph-by-paragraph verification against the terminology tables, and
  the [待核] marking rule for fragments that cannot be identified.
- The Whisper pipeline systematically garbles Buddhist terms, so raw
  drafts must never reach the wiki unverified.
- Backfill batches so far: 175 episodes verified in batches 1–6 (105
  [待核] marks in total, four unidentifiable content-bearing fragments);
  batch 7 (0233–0241): 27,006 chars, 194 paragraphs, 9 [待核]; batch 8
  (0242–0248): 22,047 chars, 155 paragraphs, 3 [待核].

## Weekly backfill check

- Runs Mondays at about 11:55 Toronto time, after the 09:45 weekly sync.
- Compares the live catalog with the wiki doc files.
- Reports only when new stub episodes exist. It never verifies or pushes
  on its own.
- A new stub episode is a 3-line stub file (metadata line only). Verified
  transcripts are pushed as a normal pull request only after the user
  approves the push.

## URL builders

Build every media and text URL through the builders in
`~/workspace/xwcz/wiki/tools/api_client.py` — never hand-build a URL.
Verified against that file (Dec 26, 2026):

- `request(path, params=None, base_url=API_BASE_URL)` — low-level API call;
  base URL `https://api.xwcz.org/api/v1/`
- `category_list(model="video", cid=None)` — top-level categories, or
  subcategories under `cid`
- `album_list(cid, page=1)` — albums in a category
- `video_list(aid, page=1)` — episodes in an album
- `video_content(eid)` — transcript HTML for one episode
- `build_numbered_asset_url(host, folder, num, ext)` — numbered asset URL
- `get_text_url(num, variant="CHT", ext="doc", host=...)` — transcript doc
- `get_audio_mp3_url(num, host=...)` — mp3 (404 for 16-060)
- `get_video_mp4_url(num, host=...)` — mp4 (404 for 16-060)
- `get_video_hls_url(num, host=...)` — HLS playlist (the working one
  for 16-060)
- `get_poster_url(num, host=...)` — episode poster

Media hosts in the same file: `primary` `https://v.xwcz.org/`,
`backup` `https://v2.xwcz.org/`, `live` `https://live.xwcz.org/`.
