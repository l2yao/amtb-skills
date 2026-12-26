# Reading guide: how to read and understand the AMTB LLM wiki

This guide teaches you how to find, read, and answer from the wiki. Read it before you answer a question from the wiki. All paths below are relative to the inner amtb directory at ~/workspace/amtb/amtb unless a path says otherwise.

## The three layers

- The raw sources under amtb/doc are the teaching itself.

- The wiki under amtb/wiki is the map to the teaching.

- The schema in ~/workspace/amtb/AGENTS.md and wiki/SCHEMA.md defines the page templates and the link formats.

- Read the raw transcript when a claim matters and use the wiki page to find it.

## How the wiki is organized

- wiki/index.md is the content catalog organized by category and every ingested page gets one line with a link and a one-line summary.

- index.md covers ingested pages only and it does not list every series.

- wiki/raw-manifest.md is the complete catalog of every raw series and it is the place to check whether a series exists at all.

- A category page such as wiki/認識佛教.md states what the category covers and lists its topic pages.

- A topic page such as wiki/認識佛教/認識佛陀教育.md covers one sutra or subject and lists its series.

- A source page such as wiki/認識佛教/17-001.md covers one series and carries its 概要, its 重點, and its per-episode reference table.

- A concept page such as wiki/概念/念佛.md covers one term across many series with a definition and cited points from each source.

- An answer page under wiki/問答 files a durable comparison, analysis, or synthesis.

- wiki/log.md is the append-only activity log and you parse it with `grep "^## \[" wiki/log.md`.

- wiki/raw-manifest.md is generated from amtb/doc and you regenerate it with `python wiki/tools/gen_manifest.py` when the corpus changes.

## What a source page is

- The frontmatter names the series and its facts.

- code is the series code such as 17-001.

- title is the teaching title such as 認識佛教.

- date and place record when and where the teaching was given and both stay blank when the raw line has no value.

- pages is the count of real episodes with transcripts.

- raw is the raw folder path under doc.

- media lists the audio and video types from the category JSON flags.

- tags are the topics the series touches.

- The header block repeats the same facts in plain text for a reader who skips the frontmatter.

- 概要 is a one-paragraph synthesis of what the series teaches.

- 概要 is written by an agent after reading the series transcripts and it is a reading aid rather than a quotation.

- 重點 is a list of the key teachings and each bullet carries an episode citation such as 〔17-001-0001〕.

- The citation on a 重點 bullet tells you exactly which episode to open to verify that point.

- 相關概念 links the concept pages the series touches.

- 相關頁面 links the topic page and related series.

- 原始資料與影音 is a per-episode table of text links and media links for every episode with no omission.

- New reference rows list himp4 only because mp3 links return 404 site-wide while himp4 works.

- Older rows may still list mp3 links and those links are dead until they are revised.

## How to find something

- Start from wiki/index.md when you already know roughly which category or topic holds the teaching.

- Start from wiki/raw-manifest.md when you need the complete catalog or when index.md does not list the series.

- Follow the category page to the topic page and then to the source page.

- Use the source page reference table to locate an episode and then read the raw transcript under doc.

- Locate a series by code with the manifest and with a folder search.

- Locate a series by title with a manifest search on the title words.

- Locate episodes by date with a manifest search on the date in the form YYYY/M/D.

- Locate a phrase with a scoped search first and a corpus-wide search second.

- Scope a phrase search to one series folder when you know the series.

- Run a corpus-wide phrase search only when the series is unknown and expect about 15 seconds for it to finish.

## Search patterns

Run every command from ~/workspace/amtb/amtb.

```
grep '29-517' wiki/raw-manifest.md
grep '放不下' wiki/raw-manifest.md
grep '1998/5/18' wiki/raw-manifest.md
find doc -type d -name '29-517'
rg -g '*.md' -l '放不下就不能去' doc/開示問答與活動/精選節錄/29-517/
rg -g '*.md' -l '放不下就不能去' doc/
head -1 doc/開示問答與活動/精選節錄/29-517/0001.md
```

- The first three patterns search the manifest by code, by title words, and by date.

- The fourth pattern finds the raw folder for a series code.

- The fifth pattern searches one series folder for a phrase.

- The sixth pattern searches the whole raw corpus for a phrase.

- The seventh pattern reads the metadata first line of one episode.

- Limit every phrase search to .md files with `-g '*.md'` so .doc files do not match.

## How to read a raw transcript

- Read the first line as metadata in the form title, episode count, date, place, and file name.

- The file name ends in CODE-PAGE such as 29-517-0001.

- A field may be missing and a missing field stays blank rather than guessed.

- The 29-517 first lines carry no date and no place because the series is excerpts from many teachings.

- The 12-045 first line carries a date and a place because the series is one continuous lecture.

- Read the body after the blank line as the teaching text itself.

- An excerpt transcript may close with a 恭錄自 line naming the origin series and episode.

- Treat the transcript as the authority when it disagrees with a wiki page.

- A real transcript has teaching text after the metadata line.

- A stub has no teaching text and it is skipped rather than read as content.

- A 128-byte file holding only the 無檔案或沒有權限 alert is a stub.

- An empty file or a one-line 無文字稿 file is a stub.

- Run scripts/check_stubs.py on new episode files to flag stubs before you count them.

- The 12-045 episodes 0961 to 1060 are all stubs and the series stays at 960 real episodes.

- The 29-517 episodes 0807 to 0838 are all stubs and the series stays at 806 real episodes.

## How to answer a question

- Trace the question to a series and an episode before you write anything.

- Read the raw transcript of that episode and quote it sparingly and verbatim.

- Cite each claim as 〔CODE〕 for a whole series or as 〔CODE-NNNN〕 for one episode.

- Trace a concept across series through the concept page and its 相關概念 links.

- Check whether a claim is actually in the corpus before you state it.

- Search the corpus for the key phrase when you are unsure whether the teaching says it.

- Say plainly when the corpus does not contain an answer instead of filling the gap from general knowledge.

- File a durable answer as an answer page under wiki/問答 when it is a comparison, analysis, or synthesis and update index.md and log.md.

## What the corpus itself is

- The teacher is 淨空老法師 and the source is amtb.tw.

- All teaching text is Traditional Chinese.

- A series is one teaching title and it may run from one episode to thousands.

- Long lectures and short excerpt series sit side by side in the same catalog.

- The 29-517 series 兩分鐘開示 holds 806 short excerpts drawn from longer lectures.

- Its excerpts come from series such as 01-011, 02-040, 02-041, 12-017, and 07-002.

- The 12-045 series 華嚴經講述菁華 holds 960 episodes excerpted from the long 華嚴 lecture 12-017.

- The 12-017 series 大方廣佛華嚴經 holds 2,121 episodes and it is the long lecture behind 12-045.

- The 17-001 series 認識佛教 holds 7 episodes and it is the most complete systematic teaching on Buddhism as education.

- The same teaching may appear in both a long lecture and an excerpt series.

- As of Dec 21, 2026 the catalog listed 2,182 series and 30,879 episodes and the manifest listed 21,133 pages.

- Treat every count as a dated baseline and check ~/MEMORY.md and the goal run logs for the current one.

## Worked example

- Question: 很想去極樂世界，但又放不下，怎麼辦？

- Step 1: search the manifest for the title words with `grep '放不下' wiki/raw-manifest.md`.

- The match is at wiki/raw-manifest.md line 1990 and it names series 29-517 with 806 episodes and raw path doc/開示問答與活動/精選節錄/29-517/.

- Step 2: read the source page at wiki/開示問答與活動/29-517.md.

- Its 概要 at line 24 names the teaching and its 重點 first bullet at line 30 cites 〔29-517-0001〕.

- Step 3: read the transcript at doc/開示問答與活動/精選節錄/29-517/0001.md.

- Line 1 is the metadata and it carries the title, 第一集, and 檔名：29-517-0001 with no date and no place.

- Line 3 is the body and it answers the question directly.

- Step 4: cross-check the origin with `rg -g '*.md' -l '放不下就不能去' doc/`.

- The same passage appears in doc/淨土五經一論/阿彌陀經/01-011/0001.md.

- Line 3 of the excerpt closes with 恭錄自：01-011佛說阿彌陀經要解第一集, which names 01-011 as the origin series.

- Cited answer: 想去就必須放下, in the teacher's words: 「你放不下就不能去，這很簡單，你要想去就必須放下。」

- He gives the Taiwan to America analogy: 「你不放下台灣，你就到不了美國。」

- The full citation is 〔29-517-0001〕 and the origin series is 01-011.
