# Media hosts and stub convention

## Media hosts

Media URLs are never hand-built. They come from the URL builders in
`wiki/tools/api_client.py` (`get_video_mp4_url`, `get_audio_mp3_url`,
`get_video_hls_url`, `get_poster_url`), which take an episode code such
as `PC-034-0001` and return a URL of the form:

- mp4: `https://s.liuhejing.cc/mp4/PC/PC-034/PC-034-0001.mp4`
- mp3: `https://s.liuhejing.cc/mp3/PC/PC-034/PC-034-0001.mp3`
- HLS: `https://s.liuhejing.cc/m3u8/PC/PC-034/PC-034-0001/PC-034-0001.m3u8`
- poster: `https://s.liuhejing.cc/image/PC/PC-034/PC-034-0001.jpg`

The hosts, defined as `MEDIA_HOSTS` in `wiki/tools/api_client.py`, are:

- Primary: `https://s.liuhejing.cc/`
- Backup: `https://d.liuhejing.cc/`

The backup host is used only when the primary host fails for that asset.
The asset path is identical on both hosts; only the host prefix changes.

## Stub convention

Xiulinhe differs from the XWCZ and AMTB wikis here: episodes with no
transcript upstream are **kept** as stub pages, not skipped.

- A stub page has its normal metadata first line
  (`题目　　（共N集｜第N集）　　日期　　档名：NUM`) and a body of just
  `暂无` (rendered as `<p>暂无</p>`).
- Never invent transcript content for a stub, and never drop a stub for
  being empty.
- Stubs still appear in the per-episode reference tables and in the
  manifest counts, so a reader can see the episode exists but has no
  transcript yet.
- Record stub counts in the sync log and in the pull request body, so the
  next run can see them. Count them with `scripts/count_stubs.py`, which
  reports stub vs real pages per album and in total.
- A stub is not the same as a failed download: a zero-byte file or a
  "no file / no permission" alert page is a skipped episode (see
  `references/verification.md`), not a stub.
- If a later sync fills a stub with a real transcript, the stub is
  replaced by the fetched content through `download.py` as usual; the
  stub count then drops by one.
