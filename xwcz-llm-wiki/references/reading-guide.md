# Reading guide for the XWCZ LLM wiki

Read this before you answer a question from the wiki. The wiki sits
between the reader and the raw corpus, and this guide shows how to move
through it from a question to a cited answer.

## How the wiki is organized

- The wiki has three layers, and each layer has one job.

- The raw corpus under doc/影音/ holds one markdown transcript per
  episode, and it is the only source of quoted text.

- The wiki under wiki/ holds the readable layer, and it summarizes the
  raw corpus and points back to it.

- The schema in AGENTS.md and wiki/SCHEMA.md holds the page templates
  and the conventions.

- Work in the local clone at ~/workspace/xwcz, and run every search from
  the repo root.

## What each layer is for

- wiki/index.md is the content catalog by category, and it is the entry
  point for every question.

- A category page such as wiki/樂在正論.md lists its albums with one
  line each, plus a short synthesis of what the category covers.

- A topic page such as wiki/樂在正論/忠恕之道.md lists the albums in
  one subcategory or theme.

- A source page such as wiki/樂在正論/會聽話、聽懂話.md covers one
  album, and it carries 概要, 重點, related concepts, related pages,
  and a per-episode reference table.

- A concept page such as wiki/概念/師承.md traces one term across
  albums, with a definition, how each album presents it, key quotes
  with citations, and related concepts.

- An answer page under wiki/問答/ files a durable answer, such as a
  comparison or a synthesis, so it can be found again.

- wiki/log.md is the append only activity timeline, and each entry
  starts with a date and a type such as ingest, query, answer, lint,
  or schema.

- wiki/raw-manifest.md is the generated catalog of raw albums, with one
  row per album giving its title, subcategory, episode count, and raw
  path under doc/影音/.

- catalog.json at the repo root is the full category to album to episode
  tree walked from the public API, and it carries each episode id, code,
  title, and lecture date.

## What 概要 and 重點 are

- 概要 is one paragraph that says what the album teaches, in the order
  the teaching presents it.

- 重點 is a list of the album key teachings, one bullet per teaching,
  each carrying its episode citation.

- Both are derived from the transcripts, and they are never invented.

- A 重點 bullet is a summary, not a quote, so quote the transcript
  itself when you need exact words.

- The transcript is the authority, and the source page is the map to it.

## How to find something

- Start from wiki/index.md, find the category, then follow the source
  page link.

- Use the source page reference table to locate an episode, then read
  its raw transcript under doc/.

- Search by episode code with `rg "15-003-0001" doc/` from the repo
  root, and the matches show the metadata line and every mention.

- Search by phrase with `rg "師承三個條件" doc/` from the repo root,
  and the matches show which episodes carry that phrase.

- List only the matching files with `rg -l "pattern" doc/`.

- Find a raw file by name with `find doc -name "16-060-0232.md"`.

- Find an album by title in the manifest with
  `grep "再談弟子規" wiki/raw-manifest.md`, and the row gives its
  episode count and raw path.

- Find an album and its episodes in the catalog with
  `jq -r '.categories[] | select(.title=="樂在正論") | .albums[] | select(.title=="會聽話、聽懂話")' catalog.json`.

- Find one episode date in the catalog with
  `jq -r '.categories[] | select(.title=="樂在正論") | .albums[] | select(.title=="會聽話、聽懂話") | .episodes[0].lecture_time' catalog.json`.

- Use the catalog when you need an episode by code, title, or date,
  and use the manifest when you need the raw path of an album.

## How to read a source page

- Read the frontmatter first, because it carries type, category, topic,
  code, title, date, place, pages, raw path, media, tags, and updated.

- code is the series prefix, which is the first two segments of the
  episode num, such as 15-003 for episode 15-003-0001.

- pages is the episode count, and raw is the raw folder path under
  doc/影音/.

- media lists the link types the page offers, such as CHT, mp3, mp4,
  or m3u8, and only links that were tested live are listed.

- Read 概要 for what the album teaches, then read 重點 for the key
  teachings with their citations.

- Follow the 相關概念 wikilinks to the concept pages, and follow 相關
  頁面 to related albums and topics.

- Use the 原始資料與影音 reference table to reach one episode, because
  the table lists every episode with its text and media links and is
  never truncated.

## How to read a raw transcript

- Read the first line first, because it is the metadata, in the form
  題目 （共N集｜第N集） 日期 檔名：NUM.

- A real first line looks like this:
  會聽話、聽懂話　　（共1集｜第1集）　　2020-03-30　　檔名：15-003-0001

- The fields are the episode title, the total and current episode
  numbers, the lecture date, and the file code.

- The body after the metadata line is the teaching text, in paragraph
  form, in Traditional Chinese.

- The file name is the episode code, such as 15-003-0001.md, and the
  folder name is the album title in Chinese.

- Leave a field blank when the raw line does not carry it, and never
  invent metadata.

## How to tell a real transcript from a stub

- A real transcript has the metadata line plus a body of teaching text.

- A stub has the metadata line only and no body, such as
  doc/影音/修持方法/信願持名/動畫《念佛成佛二十則》/x10-106-0001.md,
  which is 3 lines with the title line and two blank lines.

- Episodes with no upstream transcript are stubs, and they are skipped,
  never ingested.

- A download holding only a no file or no permission alert is also a
  skipped episode, not a real episode.

- Exclude a stub from wiki pages, reference tables, manifests, and
  counts, and record it in log.md only.

- Album 16-060 淨業導航 is the one exception to the upstream rule,
  because its transcripts are Whisper derived, and the details are in
  references/episode-16-060.md.

## How to answer a question

- Trace the question to an album and an episode before you write
  anything.

- Read the source page first for orientation, then read the raw
  transcript for the answer.

- Quote the transcript sparingly and verbatim, and never paraphrase a
  quote as if it were one.

- Cite an album as 〔16-058〕 and a single episode as 〔16-058-0002〕.

- Trace a concept across albums through the concept pages and their
  wikilinks, and compare how each album presents it.

- Check whether the claim is actually in the corpus before you state
  it, and say so plainly when it is not there.

- Search the corpus with rg before you claim a teaching says something,
  because a source page summary is not proof of the exact words.

- File a durable answer as an answer page under wiki/問答/, and update
  index.md and log.md when you file it.

## What the corpus itself is

- The teacher is 成德法師, and the corpus is his teachings published
  by xwcz.org.

- All wiki page content is Traditional Chinese, and sources are never
  auto-translated.

- The corpus covers Pure Land practice, traditional culture, 弟子規,
  因果, 孝親尊師, and commentary on the sutras.

- Albums are the series unit, and one episode is one 集.

- The catalog holds 15 top level categories, and the original 13 are
  樂在正論, 菩薩修德, 孝親尊師, 深入經藏, 修持方法, 傳統文化,
  國際交流, 深信因果, 答疑解惑, 寓教於樂, 弘護正法, 德音瞭了,
  and 再談弟子規, with 視頻更新 and 未分類 added later.

- Major series include 再談弟子規 (16-058), 《無量壽經》學習分享
  (13-005), and 淨業導航 (16-060).

- Albums relate through shared concepts, shared categories, and the
  wikilinks on their source pages, and the concept pages are the
  cross-album index.

- As of Dec 21, 2026 the catalog held 330 albums and 2,706 episodes,
  and the manifest listed 309 albums and 2,703 episodes, so read
  ~/MEMORY.md and the goal run logs for the current counts before you
  quote any number, and date every count you report.

## Worked example

- Question: 師承有哪三個條件？

- Step 1: open wiki/index.md and find the 樂在正論 section, which
  lists [[樂在正論/會聽話、聽懂話]] as 會聽話、聽懂話（15-003，1 集）.

- Step 2: open the source page wiki/樂在正論/會聽話、聽懂話.md, and
  its 重點 bullet reads 師承三條件即法器之學，五年學戒為立正知見,
  with 相關概念 linking [[概念/師承]].

- Step 3: use the reference table on the same page, which lists
  episode 1 as 15-003-0001 with its raw path
  doc/影音/樂在正論/會聽話、聽懂話/.

- Step 4: open doc/影音/樂在正論/會聽話、聽懂話/15-003-0001.md,
  and its first line reads
  會聽話、聽懂話　　（共1集｜第1集）　　2020-03-30　　檔名：15-003-0001.

- Step 5: read lines 20 to 22 of the same file, which state the three
  conditions verbatim.

- Line 20: 而這三個條件就是一個很重要的學習態度。只能聽一個善知識的話，一個老師一條路，兩個老師兩條路，三個老師三岔路，四個老師十字街頭。

- Line 21: 第二個，以前所學一概不承認。其實這個就是對治我們的傲慢，我們心裡還覺得以前學了點東西、有什麼，那這杯子沒有倒空，怎麼接法？

- Line 22: 第三，要看一切書，其實延伸開來就是接觸一切人事物，都要老師同意，老師判斷我們的狀況。

- Step 6: cross-check the concept page wiki/概念/師承.md, whose 要點
  bullet states the same three conditions in short form and cites
  〔15-003〕.

- Answer: 師承的三個條件是，只聽一家之言，以前所學一概不承認，
  看書接物須師同意〔15-003-0001〕.
