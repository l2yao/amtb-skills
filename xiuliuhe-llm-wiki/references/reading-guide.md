# Reading guide for the xiuliuhe LLM wiki

This guide teaches you how to read and understand the wiki. It is the deep workflow behind the short reading section in `SKILL.md`. Work in the local clone at `~/workspace/xiuliuhe` for every step below.

## How the wiki is organized

- The wiki has three layers, and each layer has one job.

- The raw corpus under `doc/` is the evidence, and you never hand-edit it.

- The wiki pages under `wiki/` are the understanding, and you write them from the raw corpus.

- The schema in `AGENTS.md` at the repo root and `wiki/SCHEMA.md` is the rulebook, and you read both before you change any wiki page.

- The layers stay separate so a reader can always drill from a claim on a wiki page down to the transcript line it came from.

## What each layer is for

- `wiki/index.md` is the content catalog, and it lists every source page and concept page by category with a one-line summary each.

- A category page such as `wiki/无量寿经.md` or `wiki/专题讲演.md` lists the albums in that category with one-line descriptions plus a short synthesis of what the category covers.

- An album source page such as `wiki/专题讲演/智海拾零.md` is one page per album, and it holds the album summary, the key teachings, the concept links, and the full per-episode reference table.

- A concept page under `wiki/概念/` follows one idea across many albums, and the pages that exist now cover 念佛, 修心, 因果, and 修六和.

- A per-episode reference table lives at the bottom of each source page under the heading 原始资料与影音, and it lists every episode with its code, its transcript link, and its audio and video links.

- `wiki/log.md` is the append-only activity log, and every entry starts with `## [YYYY-MM-DD] type|detail` with types such as ingest, query, answer, lint, and schema.

- `wiki/raw-manifest.md` is the generated catalog of all raw albums, and it is rebuilt by `python wiki/tools/gen_manifest.py` on each sync.

- The raw corpus under `doc/影音/<类别>/<相簿>/<NUM>.md` holds one markdown file per episode, and the file name is the episode code such as `PC-046-0001.md`.

- `catalog.json` at the repo root holds the full category, album, and episode tree from the source API, and it is the machine-readable map of the whole corpus.

## What a source page 概要 and 重点 are

- 概要 is one summary of what the album teaches, written after reading the album transcripts.

- 重点 is a list of the album key teachings, and each bullet cites the episode codes it came from such as `〔PC-046-0001〕`.

- Both are derived from the transcripts, not from the album title alone, and you check them against the raw files before you repeat them.

- A source page may flag its own 概要 and 重点 as provisional when they were written from titles and series information before the transcripts were read in full, and you treat such a page as a pointer to the transcripts rather than as settled understanding.

- Routine syncs never rewrite an existing 概要 or 重点, and a deep-read summary stays a separate draft for user approval.

## How to find something

- Start from `wiki/index.md` and find the category that fits the question.

- Open the category page, then open the album source page that fits best.

- Read the source page 概要 and 重点 to see whether the album covers the question, and use its reference table to locate the episode.

- Open the raw transcript under `doc/` for the episode and read the passage itself before you answer.

- When the question is about a concept rather than one album, start from the concept page under `wiki/概念/` and follow its per-album sections and citations.

- When the question spans albums, collect the episode citations from each relevant source page first, then read each cited transcript.

## Searching the local clone

- Search by episode code with ripgrep from the repo root.

```
rg -l "PC-046-0001" doc/
```

- Search by phrase across all transcripts with ripgrep from the repo root.

```
rg "红斑狼疮" doc/影音/
```

- Search by phrase inside one album only by passing that album folder.

```
rg "恶缘恶度" doc/影音/专题讲演/智海拾零/
```

- Find every stub page with grep from the repo root.

```
grep -rl "^暂无$" doc/影音/
```

- Find every log entry with grep from the repo root.

```
grep "^## \[" wiki/log.md
```

- Use `catalog.json` to locate an episode by code, title, or date, since it holds every album with its episodes, titles, and lecture dates.

- Run this from the repo root to find an episode by its code and print its album, title, and date.

```python
import json

catalog = json.load(open("catalog.json"))
code = "PC-046-0001"
for category in catalog["categories"]:
    for album in category["albums"]:
        for episode in album["episodes"]:
            if episode["num"] == code:
                print(album["title"])
                print(episode["title"])
                print(episode["lecture_time"])
```

- Run this from the repo root to find episodes by a title phrase and print each match with its code and date.

```python
import json

catalog = json.load(open("catalog.json"))
phrase = "智海拾零"
for category in catalog["categories"]:
    for album in category["albums"]:
        for episode in album["episodes"]:
            if phrase in episode["title"]:
                print(episode["num"])
                print(episode["title"])
                print(episode["lecture_time"])
```

- Use `wiki/raw-manifest.md` to check which albums exist in the raw corpus and how many episodes each one holds.

- Treat a catalog date of 1970-01-01 as a placeholder, and take the real date from the transcript header instead.

## How to read a source page

- Read the frontmatter first, since it gives you the code, the category, the episode count, the date, and the raw folder path.

- Read 概要 for the album in brief, then 重点 for the teachings with their episode citations.

- Follow 相关概念 to the concept pages, and follow 相关页面 to related albums.

- Use the 原始资料与影音 table to reach a specific episode, and never skip episodes when you cite a table.

- Check the frontmatter `updated` date, since an older page may predate episodes added later.

## How to read a raw transcript

- Read the first line first, since it is metadata in the form `题目　　（共N集｜第N集）　　日期　　档名：NUM`.

- The first line gives you the episode title, its position in the series, its date, and its code, and the code is the key you cite and search by.

- The total in the first line can go stale as a series grows, so trust the folder contents and `catalog.json` over an old first line when they disagree.

- The body after the first line is the transcript itself, and that is the only text you quote.

- Frontmatter fields on a source page mean the same as the raw metadata, with `code` as the series prefix from the first two segments of the episode code, `pages` as the episode count, `raw` as the raw folder path, and `media` as the link types available for the episodes.

- A real transcript has teaching text in the body, and a stub has a body of just `暂无` in the file, rendered as `<p>暂无</p>`.

- A stub is kept, not skipped, and it means the episode exists upstream but has no transcript yet.

- Never invent transcript content for a stub, and never drop a stub for being empty.

- A zero-byte file or a download holding only a no file or no permission alert is a failed download, not a stub, and it is recorded in the log only.

## How to answer a question

- Trace the question to an album and an episode before you write any answer.

- Read the cited transcript passage yourself, and quote it sparingly and verbatim.

- Cite every claim with the repo citation form, using `〔PC-034〕` for a whole album and `〔PC-046-0001〕` for a single episode.

- Trace a concept across albums through the concept pages and the wikilinks on each source page, and cite each album you draw on.

- Check whether a claim is actually in the corpus before you state it, and search the raw files when you are unsure.

- Say plainly when the corpus does not contain the answer, and name the albums you checked.

- Never answer from a source page summary alone when the question asks what the teacher said, since the summary is your guide to the transcript, not the evidence itself.

- File a durable answer as an answer page under `wiki/问答/`, update `index.md`, and append a `query` or `answer` entry to `log.md`.

## What the corpus itself is

- The teacher is 刘素云老师 of 修六和, and the source is the public site m.xiuliuhe.org.

- The corpus has two top-level categories, 无量寿经 and 专题讲演, plus 公告, which has zero episodes and gets no doc folder.

- The 无量寿经 category holds three rounds of the same teaching, and the three 回 relate as successive re-teachings of 《佛说大乘无量寿庄严清净平等觉经》.

- The first round is 《無量壽經》複講第一回 with code 56-214, 70 episodes, first taught 2018-03-12.

- The second round is 《無量壽經》複講第二回 with code PC-011, 100 episodes, first taught 2020-11-21.

- The third round is 《無量壽經》複講第三回 with code PC-034, 90 episodes, first taught 2024-08-02.

- 智海拾零 with code PC-046 is a 专题讲演 album of question and answer teachings from 2026, and it began with 12 episodes and later grew to 19.

- The 专题讲演 category holds the topical teachings, and its albums range from single-episode talks to multi-episode series such as 智海拾零 and 慧海拾貝.

- As of Dec 21, 2026 the catalog held 37 albums and 396 episodes, the manifest held 36 albums and 396 episodes, and 105 of the 396 doc files were stubs with 291 holding real text.

- Check `~/MEMORY.md` and the goal run logs for the current baseline before you trust any count in this guide.

## Worked example

- Question. 刘素云老师是什么因缘开始学佛的.

- Step one. Open `wiki/index.md` and find the 专题讲演 section, which lists `[[专题讲演/智海拾零]]` as 智海拾零 (PC-046), 共19集.

- Step two. Open `wiki/专题讲演/智海拾零.md` and read its 重点, which carries the bullet on 学佛因缘与重病度入佛门 citing `〔PC-046-0001〕`.

- Step three. Use the source page reference table to locate episode 1, which is `PC-046-0001`.

- Step four. Open `doc/影音/专题讲演/智海拾零/PC-046-0001.md` and read its first line, which is `智海拾零-第1集　　（共12集｜第1集）　　2026-03-28　　档名：PC-046-0001`.

- Step five. Read line 17 of the same file, which says `二〇〇〇年，我系统性红斑狼疮病总爆发，来势凶猛，一下子就面临着死亡。`

- Step six. Read line 120 of the same file, which says `我是恶缘恶度进佛门的。`

- Answer. 刘素云老师因2000年系统性红斑狼疮总爆发、面临死亡而入佛门，她自述是恶缘恶度进佛门。`〔PC-046-0001〕`

- The two quoted sentences are verbatim from lines 17 and 120 of `doc/影音/专题讲演/智海拾零/PC-046-0001.md`, and the citation follows the repo form for a single episode.
