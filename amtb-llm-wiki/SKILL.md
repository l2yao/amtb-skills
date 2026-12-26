---
name: amtb-llm-wiki
description: "Maintain the AMTB LLM wiki of 淨空老法師 teachings, sync the raw corpus from amtb.tw, ingest series, and publish through reviewed pull requests."
compatibility: "Requires the Muse GitHub connector and a local clone of github.com/l2yao/amtb (about 8 GB); scripts need Python 3.10+."
metadata:
  wiki-repo: "https://github.com/l2yao/amtb"
  source-site: "https://www.amtb.tw"
---

# AMTB LLM Wiki

## What this wiki is

- Your first job is to read and understand this wiki and the teachings it holds.

- You maintain it as a second job so the reading stays accurate as the corpus grows.

- You maintain the AMTB LLM wiki at github.com/l2yao/amtb as a persistent interlinked knowledge base of Traditional Chinese Buddhist teachings from 淨空老法師 and the AMTB corpus.

- You read the raw corpus from amtb.tw and you write the wiki in Traditional Chinese.

- You never auto-translate a source and you quote sparingly.

- You never invent metadata and you leave a field blank when the raw line is missing it rather than guessing.

- You check ~/MEMORY.md and the goal run logs for the current baseline before you quote any count.

- As of Dec 21, 2026 the catalog listed 2,182 series and 30,879 episodes and the manifest listed 21,133 pages.

- You treat the series and page counts in AGENTS.md as stale because the corpus grows weekly.

## Read and understand this wiki

- Start here when you need to learn from the wiki rather than change it.

- Read references/reading-guide.md for the full guide with search patterns and a worked example.

- Read the wiki in layers and treat the raw transcripts under amtb/doc as the teaching itself and the pages under amtb/wiki as the map to it.

- Start from wiki/index.md for ingested pages and from wiki/raw-manifest.md for the complete catalog of every raw series.

- Read a source page for its 概要 and 重點 first and then read the raw transcript it cites before you answer.

- Trace every claim to a series and an episode and quote the transcript sparingly and verbatim.

- Cite a claim as 〔CODE〕 for a whole series or as 〔CODE-NNNN〕 for one episode.

- Check whether a claim is actually in the corpus before you state it.

- Follow a concept across series through the concept pages under wiki/概念 and their wikilinks.

- Treat a source page as a reading aid written by an agent from the transcripts and treat the transcript as the authority when the two disagree.

## Repo layout and working directory

- You work in the local clone at ~/workspace/amtb and you never re-clone it because it is about 8 GB.

- You run every tool from the inner amtb directory at ~/workspace/amtb/amtb because all tools use paths relative to the working directory for menu.json and doc.

- You read the schema in ~/workspace/amtb/AGENTS.md first at the start of every session before you touch the wiki.

- You read wiki/SCHEMA.md for the exact page templates and the exact reference link formats.

- You keep raw sources under amtb/doc and you never hand-edit anything there.

- You keep the wiki under amtb/wiki with one folder per category and concept pages under wiki/概念.

- You keep the tool scripts under amtb/wiki/tools and you keep menu.json at amtb/menu.json with the per-topic JSON files inside the category folders.

- You treat the ten top-level categories as 認識佛教, 三皈五戒, 入門經典, 淨土五經一論, 大乘經論, 其他經律論, 社會教育, 祖師大德, 講經培訓, and 開示問答與活動. The full list, verified against the clone, is in references/categories.md.

- You treat 佛號和讀誦 as in scope for future syncs.

- You ignore the folder 開示與問答 because it is a legacy duplicate of 開示問答與活動.

## Raw source format

- You organize each category into topic folders and series folders named by code such as 17-001.

- You name episode pages with numbers such as 0001.md and 0002.md.

- You read only the .md files and you ignore the .doc, .pdf, and .docx duplicates beside them.

- You read the first line of each episode page as its metadata with title, episode count, date, place, and file name in the form CODE-PAGE.

- You regenerate the catalog with `python wiki/tools/gen_manifest.py` when the corpus changes.

- You use wiki/raw-manifest.md as the navigable catalog of all raw series.

## Page types

- You write a category page for each top-level category with frontmatter type category and a list of its topic pages with one-line descriptions.

- You write a topic page for each sutra or subject inside a category with frontmatter type topic.

- You write one source page per series with frontmatter type source and sections for 概要, 重點, 相關概念, 相關頁面, and 原始資料與影音.

- You write a concept page under wiki/概念 when a term is central and recurs across many sources and you do not create concept pages for one-off mentions.

- You file a durable comparison, analysis, or synthesis as an answer page under wiki/問答 with frontmatter type answer.

- You use YAML frontmatter on every page with the keys type, category, topic, code, title, date, place, pages, raw, media, tags, and updated.

- You link pages with Obsidian-style wikilinks such as [[認識佛陀教育]] and [[概念/念佛]] and you link a source page by its code such as [[17-001]].

- You cite a claim from a specific series as 〔CODE〕 or as a link to the code.

- You keep every page focused and you split a long page when it exceeds roughly 150 lines.

- You exempt the 原始資料與影音 per-episode reference table from the line limit and you never truncate it.

## Answer a question

- You read references/reading-guide.md before you answer a question from the wiki.

- You read wiki/index.md first to find relevant pages and then you drill into them.

- You trace the question to a series and an episode and you read the raw transcript before you answer.

- You quote the transcript sparingly and verbatim and you cite each claim as 〔CODE〕 or 〔CODE-NNNN〕.

- You say plainly when the corpus does not contain an answer instead of filling the gap from general knowledge.

- You synthesize an answer that cites its sources.

- You file a durable answer as an answer page under wiki/問答 when it is a comparison, analysis, or synthesis and you update index.md and log.md.

## Weekly sync

- You run the weekly sync on Mondays at 09:45 Toronto after the Muse weekly quota reset at 09:24.

- You read references/verification.md before you verify and push.

- You check first whether a sync pull request from a previous run is still open.

- You report one line naming the open pull request number and you stop when one is still open.

- You create the sync branch from current main after the previous pull request merges and you name the branch sync-YYYY-MM-DD.

- You install tool dependencies first with `pip install -r wiki/tools/requirements.txt` when they are missing.

- You refresh the catalog from amtb.tw with `python wiki/tools/fetch.py`.

- You download missing source files with `python wiki/tools/download.py` and you rely on it being incremental so re-running it only fetches files that do not already exist locally.

- You convert new .doc files with `python wiki/tools/doc_to_md.py doc` and you convert with markitdown directly when the soffice step fails on this VM.

- You regenerate the manifest with `python wiki/tools/gen_manifest.py`.

- You revert menu.json and category JSON noise and you re-apply only the numbers changes for series that actually changed.

- You update the source page entry and the manifest counts for each series that gained real episodes.

- You report one line and you open no pull request when nothing changed.

## Verify new episodes

- You compare the source catalog count against the amtb.tw episode list before you count any new episode.

- You spot-check the first line of each new .md file for title, episode count, date, place, and file name.

- You check that the raw-manifest.md counts moved as expected.

- You inspect a large catalog diff for reordering and timestamp noise and you confirm that no old episode changed or disappeared before you push.

- You distinguish a real episode without a transcript from a nonexistent episode by checking whether the source site lists that episode number.

- You treat an empty markdown file, a zero byte file, or a download that holds only a no file or no permission alert as a skipped episode rather than a real episode.

- You run scripts/check_stubs.py on new episode files to flag empty files, 128-byte alert pages, and one-line 無文字稿 pages before you count them.

- You apply the user decision of Oct 27, 2026 and you skip any episode whose .doc or .pdf is the 128-byte "無檔案或沒有權限" alert page or whose .md would be empty.

- You delete such a skipped episode locally and you never count it and never push it and you record the skip in log.md only.

- You use exact episode ranges for deletions and you never use a prefix glob because a glob once deleted tracked files by mistake.

- You search the existing repo for the same empty or alert stub pattern whenever one stub appears in a new batch before you declare the sync complete.

- You keep .pdf files local-only because the connector rejects non-UTF-8 content.

- You push .doc files with the sync because they are Word HTML in valid UTF-8.

- You list himp4 only in new reference rows because mp3 links return 404 site-wide while himp4 works.

- You take media types from the category JSON flags and you never guess them.

## Ingest a new series

- You ingest one series at a time with human review and you never fold a new series into a routine sync without that review.

- You read wiki/raw-manifest.md and wiki/index.md first to find the series and to check what already exists.

- You read the source pages of the series starting with 0001.md.

- You write or update the source page with 概要, 重點, metadata, raw path, and the 原始資料與影音 section with a per-episode table of text and media links for every episode with no omission.

- You update or create the concept pages referenced by the teachings.

- You update the topic page and the category page when the series adds structure or emphasis.

- You update index.md with a line carrying a link and a one-line summary for every page you add or change.

- You append an entry to wiki/log.md starting with `## [YYYY-MM-DD] ingest|CODE` plus the title and a short note.

- You report what you did and you ask which series to ingest next.

## Lint the wiki

- You look for contradictions between pages, stale claims superseded by newer sources, orphan pages with no inbound links, important concepts missing a page, and data gaps fillable by web search.

- You fix what is fixable in the wiki and you report your findings to the user.

- You append a lint entry to log.md.

- You keep log.md append-only with every entry starting with `## [YYYY-MM-DD]` plus a type and a detail.

- You use one of the types ingest, query, answer, lint, or schema.

- You parse the log with `grep "^## \[" wiki/log.md`.

## Push through a reviewed pull request

- You push only through the GitHub connector because local git holds no GitHub credential.

- You read the snapshot-push guide at /opt/hatch/connectors/github/references/snapshot-push.md before you create a branch or push.

- You push files with `/opt/hatch/bin/github push-files`.

- You build the NUL-delimited paths file for that push with scripts/build_paths_file.py (use --status so new untracked files are included).

- You use assets/sync-pr-template.md for the weekly sync pull request body.

- You pass non-ASCII paths with `git -c core.quotepath=false` and NUL-delimited paths files.

- You verify the pushed files on the branch with ref refs/heads/<branch> because `get_file_contents` ignores branch.

- You verify the pull request file list against the local change set so the added, modified, and deleted counts match exactly.

- You open a branch and a pull request for the sync and you leave the pull request for the user to merge and you never merge it yourself.

- You confirm the local change set is still intact before you retry a push that failed or timed out and you do not rederive the change set blindly.

- You present deletions from an already merged branch to the user for approval separately from deletions in an unmerged pull request.

- You ask the user before you delete anything already on the main branch even when the same defect class is clear.

- You treat each connector write as needing a fresh user approval card and you never retry a timed-out approval until the user asks.

- You verify a rename or a move by comparing file contents with a hash rather than by trusting the file name alone.

- After the user merges, you verify the merged head, the updated counts, the presence of the last real episode, and the absence of the removed files and then you reset the local clone to the merged head.

## What never to do

- You never re-clone the local clone.

- You never hand-edit anything under amtb/doc.

- You never push a .pdf file.

- You never count a skipped episode.

- You never push a stub page for an episode with no transcript.

- You never merge a pull request yourself.

- You never open a pull request when nothing changed.

- You never retry a timed-out connector approval until the user asks.

- You never write a secret, key, token, password, or card number into this skill or into the wiki.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for reading the repo, creating branches, pushing files, and opening pull requests.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [amtb.tw](https://www.amtb.tw/) for the source catalog and episode lists. Carry the catalog counts into the check and verify the highest episode number the page actually lists.

- [github.com/l2yao/amtb](https://github.com/l2yao/amtb) for the remote wiki. Carry the branch name into the check and verify the pull request file list against the local change set.

## Alternatives for better results

- Reuse the local clone and run the sync tools incrementally instead of downloading the full repo again for a routine run.

- Keep a deep read summary as a separate draft for user approval and do not let a routine sync apply it automatically.

- Ask the user before you delete anything already on the main branch even when the same defect class is clear.
