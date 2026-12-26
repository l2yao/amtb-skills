# Reading guide for the hwadzan LLM wiki

Read this file before you answer a question from the wiki. It tells you how the wiki is organized, how to find a teaching, how to read a source page and a raw transcript, and how to answer with a citation you have verified.

## The three layers

- The wiki sits between the reader and the raw source corpus, and you read it from summary to source.

- The raw layer is hwadzan/doc/, and it holds verbatim transcripts converted from the source files.

- The wiki layer is hwadzan/wiki/, and it holds LLM-written pages that summarize and link the raw layer.

- The schema layer is ~/workspace/hwadzan/AGENTS.md plus wiki/SCHEMA.md, and it defines page types, templates, link formats and citation forms.

- You never hand-edit anything under doc/, and you change it only through the tools under wiki/tools/.

## What each part of the wiki is for

- wiki/index.md is the content catalog, and it is your starting point for every question.

- A category page such as wiki/佛事共修.md names the topics inside one category and gives a short synthesis of what the category covers.

- A topic page such as wiki/佛事共修/梵唄教學.md lists the series inside one subject and notes its thematic structure.

- A source page such as wiki/佛事共修/63-001.md covers one series, and it is the bridge between the summary and the raw transcript.

- A concept page such as wiki/概念/法器.md defines one term that recurs across many sources and shows how different series present it.

- An answer page under wiki/問答/ files a durable question and answer, such as a comparison or a synthesis, so it can be found again.

- wiki/log.md is the append-only activity timeline, and every entry starts with `## [YYYY-MM-DD] type|detail`.

- wiki/raw-manifest.md is the generated catalog of all raw series, and you use it to locate an episode by code, title or date.

- wiki/README.md is the wiki home page, and wiki/SCHEMA.md holds the exact page templates and link formats.

## What a source page holds

- The frontmatter carries type, category, topic, code, title, date, place, pages, raw, media, tags, created and updated.

- The code is the series code, such as 63-001, and the pages field is the episode count for the series.

- The raw field is the path to the raw folder under doc/, and the media field lists the audio and video types available for the series.

- The media types come only from the category JSON flags, and you never guess them.

- The 概要 is one paragraph that says what the series teaches, and it is written by reading the raw transcripts of the series.

- The 重點 lists the key teachings in groups, and each point carries a citation to the episode it comes from.

- The 相關概念 section links the concept pages the series touches, and the 相關頁面 section links the topic page and related series.

- The 原始資料與影音 section lists every episode with links to its text and media, and no episode is ever omitted from that table.

## How the 概要 and 重點 were derived

- Both sections are written at ingest time by reading the raw.md files of the series, starting with 0001.md.

- The 概要 condenses the whole series into one paragraph, and the 重點 extracts the teachings the lecturer returns to most.

- Both are summaries, not sources, so you never cite a 概要 or a 重點 as proof of a claim.

- A new series gets no source page in a sync pull request, because writing its summary belongs to a separate human-reviewed ingest workflow.

- A routine sync never applies a deep-read summary automatically, and such a summary stays a separate draft for user approval.

## How to find something

- You start at wiki/index.md and follow the category page, then the topic page, then the source page.

- You use the source page reference table to find the episode number, then you read the raw transcript under doc/.

- You run every search from the inner working directory ~/workspace/hwadzan/hwadzan.

- You search only.md files under doc/, because.doc and.pdf duplicates sit alongside them.

- To locate a series by code in the manifest, run `rg -n "63-001" wiki/raw-manifest.md`.

- To locate a series by title in the manifest, run `rg -n "法器儀規" wiki/raw-manifest.md`.

- To locate a series by date in the manifest, run `rg -n "2005/8/16" wiki/raw-manifest.md`.

- To find which wiki page covers a series, run `rg -n "63-001" wiki/index.md`.

- To find a phrase in the raw transcripts, run `rg -n --glob '*.md' "道場魚磬軍中令" doc/`.

- To find a phrase in the wiki pages only, run `rg -n "法器" wiki/`.

- To list the series inside one topic folder, run `ls doc/佛事共修/梵唄教學/`.

- To list the episodes inside one series folder, run `ls doc/佛事共修/梵唄教學/63-001/`.

- To read the activity timeline, run `grep "^## \[" wiki/log.md`.

## How to read a raw transcript

- Every transcript file is named NNNN.md, with the episode number zero-padded to four digits, such as 0001.md.

- The first line of every transcript is metadata, in the form title, lecturer, episode count, date, place and file name.

- A real first line reads `二ＯＯ五年古晉報恩念佛堂中元普度—法器儀規教學　　悟道法師主講　　（共一集）　　2005/8/16　　古晉報恩念佛堂　　檔名：63-001-0001`.

- The 檔名 at the end of the first line gives the series code and the episode number, and you use it to confirm you are reading the episode you meant to read.

- The body is the spoken teaching, and quoted verses appear in brackets with the lecturer explanation following them.

- You never invent metadata, and you leave a field blank when the raw first line is missing it rather than guessing it.

## How to tell a real transcript from a stub

- A real transcript is a multi-line.md file whose first line carries the metadata form above.

- An empty file, a zero-byte file, a 128-byte alert page or a one-line no-transcript page is a skipped episode, not a real one.

- A 128-byte alert page is a script page returned by the source site, and a one-line no-transcript page says 無文字稿.

- You run scripts/check_stubs.py to flag them, and it prints one verdict per file, ok or empty or alert or no-transcript, and it exits non-zero when any file is flagged.

- A real episode without a transcript is different from a non-existent episode, and you tell them apart by checking whether the source site lists that episode number.

- Every skipped episode is excluded from wiki pages, tables, manifests and counts, and it is recorded in wiki/log.md only.

## How to answer a question

- You trace the question to a series and an episode before you write the answer.

- You read the source page first for orientation, then you read the raw transcript for proof.

- You quote the transcript sparingly and verbatim, and you never paraphrase a quote and present it as verbatim.

- You cite a whole series as 〔63-001〕 and a single episode as 〔63-001-0001〕, and you link the source page as [[63-001]].

- You trace a concept across series through the concept pages under wiki/概念/ and through the wikilinks on each source page.

- You check whether a claim is actually in the corpus before you state it, and you say plainly when it is not there.

- You never state that a claim is in the corpus until you have found it in a transcript.

- If the answer is durable, such as a comparison or a synthesis, you file it as an answer page under wiki/問答/ following wiki/SCHEMA.md, and you update wiki/index.md and wiki/log.md.

## What the corpus itself is

- The corpus is the 華藏淨宗學會 teaching corpus, and most of its series are talks by 悟道法師.

- It also holds talks by other lecturers, including 214 series by 成德法師-蔡禮旭老師 under 儒釋道文化 and talks by 黃念祖老居士 and 劉素雲居士.

- The ten categories are 認識佛教, 淨土五經一論, 法音宣流, 儒釋道文化, 儒釋道經典, 弘法活動, 影片欣賞, 佛事共修, 多國語言 and 有聲書.

- Large series include WD02-007, a 50-episode覆講 of the 淨土大經解演義, and WD03-003, a 64-episode講解 of the 觀無量壽佛經四帖疏.

- Other large series include 51-001, 黃念祖老居士 on the 無量壽經 in 70 episodes, and 65-164, 小故事大智慧 in 80 episodes.

- The amtb corpus is a different corpus, and it is the 淨空老法師 catalog kept in the separate repo github.com/l2yao/amtb.

- You pull the hwadzan catalog with scope=hwadzan and never with scope=amtb, because scope=amtb returns the 淨空 catalog instead.

- Three series are cross-listed in the hwadzan catalog but live in the amtb repo, and they are excluded here: 02-039, 02-041 and 25-156.

- The 有聲書 category holds mostly audio, and it may have no doc/ text.

## Worked example

- Question: 為什麼法器敲得不明確，大眾的心就定不下來。

- Step 1: read wiki/index.md, and find the topic page line for [[佛事共修/梵唄教學]] and the source page line for [[佛事共修/63-001]], described there as 法器儀規教學, 2005/8/16, 古晉, 1 集.

- Step 2: read the source page wiki/佛事共修/63-001.md, and its 概要 says the talk explains 法器 and 唱念儀規 with 夏蓮居老居士《淨語》〈迦陵音〉 as its framework, and its 重點 quotes the verse about the wooden fish and chime as the command signal of the hall.

- Step 3: read the raw transcript doc/佛事共修/梵唄教學/63-001/0001.md, and confirm the first line carries 檔名：63-001-0001, so this is the episode the source page points to.

- Step 4: read line 21 of the transcript, which gives the verse itself: 【道場魚磬軍中令，號令不明眾難定。】

- Step 5: read line 23 of the transcript, which explains the verse in the lecturer own words.

- Answer: because the wooden fish, the hand chime and the large chime are the signal of the hall, like the command signal in an army, and the lecturer says 「這個號令如果不明確，大眾的心就很難定下來」〔63-001-0001〕.

- The same teaching is traced from the concept side in wiki/概念/法器.md, which quotes the same verse and links back to [[63-001]].

- A phrase search for the verse across doc/ returns 9 files, so the verse recurs in other talks too, and the source page is what narrows this question to 63-001.
