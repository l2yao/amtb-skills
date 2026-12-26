---
name: xwcz-llm-wiki
description: "Maintain the XWCZ 熏聞成種 wiki: run the weekly sync from api.xwcz.org, verify transcripts, and publish through a reviewed pull request."
compatibility: "Requires the Muse GitHub connector and a local clone of github.com/l2yao/xwcz; scripts need Python 3.10+."
metadata:
  wiki-repo: "https://github.com/l2yao/xwcz"
  source-site: "https://www.xwcz.org"
---

# XWCZ LLM Wiki

## What this wiki is

- Read this wiki first and maintain it second, because the wiki exists so an agent can answer questions from the teachings, and the sync keeps that corpus current.

- Maintain the 熏聞成種 wiki at github.com/l2yao/xwcz as a persistent interlinked knowledge base of teachings published by xwcz.org.

- Write every wiki page in Traditional Chinese, and never auto-translate a source.

- Take every raw transcript from the public xwcz.org API, and never hand copy text into the corpus.

- Read ~/MEMORY.md and the goal run logs for the current baseline counts before you quote any number, and date every count you report.

- Treat the counts in this skill as a dated snapshot only, because the corpus grows every week.

- As of Dec 21, 2026 the catalog held 330 albums and 2,706 episodes, and the manifest listed 309 albums and 2,703 episodes.

- Cover the top level categories under wiki/, with albums as the series unit and one episode per 集.

- Quote sources sparingly, and cite an album as 〔16-058〕 or a single episode as 〔16-058-0002〕.

## Read and understand this wiki

- Start every question from wiki/index.md, then drill into a source page, then read the raw transcript under doc/.

- Trust the transcript over the summary, because a source page 概要 and 重點 are derived from the transcripts and never invented, and the transcript is the authority.

- Read the source page for orientation, then read the raw transcript for the answer.

- Quote the transcript sparingly and verbatim, and cite with the repo citation form.

- Check whether a claim is actually in the corpus before you state it, and say so plainly when it is not there.

- Trace a concept across albums through the concept pages under wiki/概念/ and their wikilinks.

- Follow references/reading-guide.md for the full reading workflows, the search patterns, and a worked example.

## How the wiki is organized

- The wiki has three layers, and each layer has one job.

- The raw corpus under doc/影音/ holds one markdown transcript per episode, and it is the only source of quoted text.

- The wiki under wiki/ holds the readable layer, with one source page per album that summarizes and points back to the raw files.

- The schema in ~/workspace/xwcz/AGENTS.md and wiki/SCHEMA.md holds the page templates and the conventions.

- wiki/index.md is the content catalog by category, and it is the entry point for every question.

- A category page lists its albums with one line each, and a topic page lists the albums in one subcategory.

- A source page carries 概要, 重點, related concepts, and a per-episode reference table that lists every episode.

- A concept page under wiki/概念/ traces one term across albums, with a definition, how each album presents it, and key quotes with citations.

- wiki/log.md is the append only activity timeline, and wiki/raw-manifest.md is the generated catalog of raw albums.

- See references/reading-guide.md for what each layer is for and how the layers link together.

## How to find something

- Start from wiki/index.md, find the category, then follow the source page link.

- Use the source page reference table to locate an episode, then read its raw transcript under doc/.

- Search by episode code with `rg "15-003-0001" doc/` from the repo root.

- Search by phrase with `rg "師承三個條件" doc/` from the repo root.

- Find a raw file by name with `find doc -name "16-060-0232.md"`.

- Locate an episode by code, title, or date in catalog.json or wiki/raw-manifest.md.

- Full search patterns and catalog lookups are in references/reading-guide.md.

## How to answer a question

- Trace the question to an album and an episode before you write anything.

- Read the source page first for orientation, then read the raw transcript for the answer.

- Quote the transcript sparingly and verbatim, never paraphrase a quote as if it were one.

- Cite an album as 〔16-058〕 and a single episode as 〔16-058-0002〕.

- Trace a concept across albums through the concept pages and their wikilinks, and compare how each album presents it.

- Check whether the claim is actually in the corpus before you state it, and say so plainly when it is not there.

- File a durable answer as an answer page under wiki/問答/, and update index.md and log.md when you file it.

- A worked example end to end is in references/reading-guide.md.

## Repo layout

- Work in the local clone at ~/workspace/xwcz, and run every sync tool from the repo root.

- Read ~/workspace/xwcz/AGENTS.md first at the start of every session, because it is the schema for the whole repo.

- Keep catalog.json at the repo root, generated by the catalog walk.

- Keep raw transcripts under doc/影音/ as one markdown file per episode, named by its code, such as 15-003-0001.md.

- Keep the wiki itself under wiki/, with one folder per top category, one source page per album, topic pages as warranted, and concept pages under wiki/概念/.

- Keep wiki/index.md as the content catalog, wiki/log.md as the append only activity timeline, and wiki/raw-manifest.md as the generated catalog of raw albums.

- Keep wiki/SCHEMA.md as the page templates, and follow it when you write or update a page.

- Read the first line of every raw page as its metadata, in the form 題目 （共N集｜第N集） 日期 檔名：NUM. Check new files with `scripts/check_episode_metadata.py` (see `references/verification.md`).

- Use Obsidian style wikilinks such as [[再談弟子規]] and [[概念/念佛]].

- Give every wiki page a YAML frontmatter block with type, category, topic, code, title, date, place, pages, raw, media, tags, and updated, using date YYYY-MM-DD.

- Keep every page focused, and split a long page when it passes roughly 150 lines.

- Keep the per-episode reference table on a source page complete, because that table is exempt from the line limit and is never truncated.

## Sync tools

- Run `python wiki/tools/fetch_catalog.py` from the repo root to walk the API through categories, subcategories, albums, and episodes into catalog.json.

- Pass no flags to fetch_catalog.py, because it takes no arguments.

- Run `python wiki/tools/download.py` to fetch missing transcripts into doc/影音/, and rerun it freely because it is incremental.

- Target one series with `python wiki/tools/download.py --only 16-058`, and preview a run with `python wiki/tools/download.py --dry-run`.

- Run `python wiki/tools/gen_manifest.py` to regenerate wiki/raw-manifest.md from the raw corpus.

- Build every media and text URL through the builders in wiki/tools/api_client.py, such as get_text_url, get_audio_mp3_url, and get_video_mp4_url, and never hand build a URL.

- Run `python wiki/tools/audit_links.py --dry-run` to report link problems without changing anything.

- Run `python wiki/tools/bulk_ingest.py --dry-run` to preview a bulk ingest, and add `--only` with a category name to limit it.

- Install dependencies only if a tool asks for them, with `pip install -r wiki/tools/requirements.txt`, because the tools are currently stdlib only.

## Weekly sync workflow

- Sync weekly on Mondays at 09:45 Toronto time, after the Muse weekly quota reset at 09:24.

- Check for an open sync pull request before you start, and if one is still unmerged, report one line naming its number and stop.

- Create each sync branch from current main only after the previous sync pull request has merged.

- Run fetch_catalog.py, then download.py, then gen_manifest.py, in that order.

- Compare the new catalog counts against the live site episode list before you count any new episode.

- Spot check the first line of each new markdown file, and confirm git status under doc/ shows only the expected new files.

- Record stub only episodes and albums in log.md, and never ingest them as wiki pages.

- Treat an empty file, a zero byte file, or a download holding only a no file or no permission alert as a skipped episode, and exclude it from pages, tables, manifests, and counts.

- Sweep the repo for the same empty or alert stub pattern whenever one stub appears, before you call the sync complete.

- Inspect a large catalog diff for reordering and timestamp noise, and confirm no old episode changed or disappeared before you push.

- Update the affected source pages, the category page, index.md, raw-manifest.md, and log.md when real transcripts arrive.

- Report a week with no changes in one line, and open no pull request.

- Ask the user before you delete anything already on the main branch, even when the defect class is clear.

## Dedup and corrections

- Verify a rename or a move by comparing file contents with a hash, and never trust the file name alone.

- Present deletions from an already merged branch to the user for approval separately from deletions in an unmerged pull request.

- Use exact episode ranges for deletions, and never use a prefix glob that can sweep up tracked files.

- Never invent metadata, and leave a field blank when the raw line does not carry it.

## Push and pull request mechanics

- Push only through the GitHub connector, because local git holds no GitHub credential.

- Name the branch sync-YYYY-MM-DD, such as sync-2026-12-21.

- Build the paths file from the local change set only, never from a full file listing, using `git -c core.quotepath=false` so non-ASCII paths stay readable and NUL-delimited output for push-files, because the snapshot rejects more than 2,000 files or 16 MiB of UTF-8 content.

- Use `scripts/build_paths_file.py` for this, and add `--status` when the change set includes untracked new files.

- Push with `/opt/hatch/bin/github push-files --owner l2yao --repo xwcz --branch sync-YYYY-MM-DD --message <message> --source-dir ~/workspace/xwcz --paths-file <paths-file>`.

- Treat push_files as a create and update operation only, because it cannot delete files or push binary content, and it rejects a snapshot over 2,000 files or 16 MiB of UTF-8 content.

- Verify a file on the branch with get_file_contents and ref refs/heads/<branch>, because a read without the ref can return main instead.

- Verify the pull request file list against the local change set so the added, modified, and deleted counts match exactly.

- Confirm the local change set is still intact before you retry a push that failed or timed out, and never rederive the change set blindly.

- Open a pull request and leave it for the user to merge, and never merge it yourself. Draft the pull request body from `assets/sync-pr-template.md`.

- Expect a fresh user approval card for each connector write, and never retry a timed out approval until the user asks for a retry.

- After the user merges, verify the merged head, the updated counts, the presence of the last real episode, and the absence of the removed files, then reset the local clone to the merged head.

- Follow `references/verification.md` for the full verification and pull request rules.

## 16-060 transcripts without an upstream text

- Treat album 16-060 淨業導航 as a special case, because its upstream has no transcripts and its mp4 and mp3 links return 404 while only the HLS stream plays.

- Produce its transcripts only through the Whisper verification workflow in [Whisper Transcript Verification](~/workspace/custom-skills/whisper_transcript_verification/SKILL.md), and never write a raw draft into doc/.

- Follow that skill for HLS capture, small model drafting, medium model re-transcription, paragraph by paragraph verification, and the [待核] marking rule.

- Run the weekly backfill check on Mondays at about 11:55 Toronto time, after the 09:45 sync.

- Let the backfill check report only when new stub episodes exist, and never let it verify or push on its own.

- See `references/episode-16-060.md` for the album's current status, the HLS-only facts, and the URL builder names.

## Ingest and lint

- Ingest one album at a time, starting with the first episode, and report what you did before you ask which album comes next.

- Write or update the album source page with 概要, 重點, metadata, the raw path, and the 原始資料與影音 section, and never omit an episode from its table.

- Create or update the concept pages the teachings reference, and create a concept page only when a term is central and recurs across albums.

- Update the category page and topic page when the album adds structure, then update index.md and append a log.md entry.

- Lint for contradictions, stale claims, orphan pages, missing concept pages, and data gaps, fix what is fixable in the wiki, report the findings, and append a lint entry to log.md.

- Prefer updating an existing page over creating a new one, and keep the wiki small and linked.

## What never to do

- Never hand edit anything under doc/, except through the sync tools, dedup deletions, or the Whisper ingest workflow.

- Never push straight to main, and never merge your own pull request.

- Never treat a catalog flag as proof, and always test the source live before you count an episode.

- Never write a raw Whisper draft into doc/ or onto a wiki page.

- Never push a .pdf or other binary file through the connector, because it rejects non-UTF-8 content.

- Never retry a timed out GitHub approval on your own, and never rederive a change set blindly after a failed push.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for reading the repo, pushing files, and opening pull requests.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [xwcz.org](https://www.xwcz.org/) for the public site behind the corpus, and check the live episode list there before you count new episodes.

- [api.xwcz.org](https://api.xwcz.org/api/v1/) for the public API the sync tools walk, and never hand build its URLs.

## Alternatives for better results

- Reuse the local clone and run the sync tools incrementally instead of downloading the full repo again for a routine run.

- Keep a deep read summary as a separate draft for user approval, and never let a routine sync apply it automatically.

- Follow references/reading-guide.md when you need to read the wiki or answer a question from it rather than sync it.

- Follow [Wiki Sync Verification](references/verification.md) for the shared verification and pull request rules, and [Whisper Transcript Verification](~/workspace/custom-skills/whisper_transcript_verification/SKILL.md) for any transcript that has no upstream text.
