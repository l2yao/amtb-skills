---
name: hwadzan-llm-wiki
description: "Sync, verify and publish the hwadzan LLM wiki from the amtb.tw corpus through a reviewed pull request."
compatibility: "Requires the Muse GitHub connector and a local clone of github.com/l2yao/hwadzan (about 3.3 GB); scripts need Python 3.10+."
metadata:
  wiki-repo: "https://github.com/l2yao/hwadzan"
  source-site: "https://www.amtb.tw"
---

# Hwadzan LLM Wiki

## What this wiki is

- Your first job with this wiki is to read and understand it, and only then to maintain it, because every sync, ingest and answer depends on knowing what the corpus already says.

- You maintain the hwadzan LLM wiki at github.com/l2yao/hwadzan, a persistent interlinked knowledge base of Traditional Chinese Buddhist teachings from the 華藏淨宗學會 corpus.

- You pull the corpus catalog from amtb.tw with scope=hwadzan and never use scope=amtb, because that returns the 淨空 catalog instead.

- You write all wiki page content in Traditional Chinese and never auto-translate a source, and you quote sources sparingly.

- You work in the local partial clone at ~/workspace/hwadzan, which is about 3.3 GB, and you never re-clone it.

- You treat every count in this skill as a dated baseline, not as current truth, and you check ~/MEMORY.md and the goal run logs for the current baseline before you report any number.

- As of Dec 21, 2026 the catalog held 1,810 series and 20,559 episodes and the manifest held 936 series and 11,005 pages.

## Read and understand this wiki

- The wiki has three layers, and you read them in order from summary to source.

- The wiki layer under hwadzan/wiki/ is the LLM-written summary layer, and the raw layer under hwadzan/doc/ is the verbatim transcript layer, and the schema layer is AGENTS.md plus wiki/SCHEMA.md.

- You start every question at wiki/index.md, which lists every wiki page by category with a one-line summary.

- You follow a category page to its topic pages, then a topic page to its source pages, and each source page carries a 概要 and a 重點 plus a per-episode reference table.

- You read the 概要 for what the series teaches and the 重點 for its key teachings, and you treat both as summaries derived from the raw transcripts, not as sources themselves.

- You verify any claim against the raw transcript under doc/ before you state it, because only the transcript is the source.

- You locate an episode by code in wiki/raw-manifest.md, which lists every series with its title, date, place and raw path.

- You search the raw corpus with ripgrep from the inner hwadzan/ directory, and you read only .md files under doc/.

- You cite a claim with the repo citation form, and you quote the transcript sparingly and verbatim.

- You trace a concept across series through the concept pages under wiki/概念/ and the wikilinks on source pages.

- You never state that a claim is in the corpus until you have found it in a transcript, and you say plainly when it is not there.

- The deep workflows for all of this live in references/reading-guide.md, and you read that file before you answer a question from the wiki.

## Repo layout and tools

- You run every tool from the inner working directory ~/workspace/hwadzan/hwadzan, because all tools use working directory relative paths for menu.json and doc/.

- You read the schema in ~/workspace/hwadzan/AGENTS.md first at the start of every session before you touch the wiki, and you follow wiki/SCHEMA.md for page templates and reference link formats.

- You keep raw sources under hwadzan/doc/ and you never hand-edit anything there, and you keep wiki pages under hwadzan/wiki/.

- You read only .md files under doc/, because .doc and .pdf duplicates sit alongside them and the .md files are the converted text.

- You treat .doc files as Word HTML in valid UTF-8, so they do push through the connector, while .pdf files never push because the connector rejects non-UTF-8 content.

- You install tool dependencies with `pip install -r wiki/tools/requirements.txt` when they are missing.

- You refresh the catalog with `python wiki/tools/fetch.py` from the working directory.

- You download new text files with `python wiki/tools/download.py` from the working directory, and you rely on it being incremental so a re-run only fetches files that do not already exist locally.

- You convert new .doc files with `python wiki/tools/doc_to_md.py doc` from the working directory.

- You regenerate the catalog with `python wiki/tools/gen_manifest.py` whenever the corpus changes.

- You use only the copies under wiki/tools/, because the older download.py and fetch.py copies at the inner directory root differ from them and lack the guards below. See references/guards.md for the exact guard values and the stale-copy warning.

## Download guards

- You never remove the guards in wiki/tools/download.py, because the upstream catalog inflates episode counts with alert stubs and cross-lists series that belong to another repo.

- You keep EXCLUDED_AMTB_SERIES as 02-039, 02-041 and 25-156, because those series live in the amtb repo even though the hwadzan catalog cross-lists them.

- You keep VERIFIED_LAST_EPISODE caps for WD20-064, WD29-003, WD29-006, WD19-036 and WD32-072, because the catalog numbers field runs past the last real episode.

- You keep SKIP_EPISODES entries for episodes probed as empty, and you re-check upstream before you lift any entry.

- You keep CANONICAL_OVERRIDE entries for WD32-072, WD20-065 and 56-053, because the catalog moved those series to new topics while the wiki keeps the original folders that source pages and links point to.

- You rely on the download tool to skip files that already exist and to skip a dual-listed series once it has downloaded in one run, so you never download the same episode twice.

- The full guard lists with their probe dates are in references/guards.md. Copy values from there, never from memory.

## Weekly sync workflow

- You run the weekly sync on Mondays at 09:45 Toronto time, after the Muse weekly quota reset at 09:24.

- You check first whether a sync pull request from a previous run is still open, and if one is open you report one line that names its number and you stop.

- You create each sync branch from current main only after the previous sync pull request has merged, and you name the branch sync-YYYY-MM-DD.

- You run fetch.py, then download.py, then doc_to_md.py, then gen_manifest.py, in that order.

- You compare the new catalog counts against the source site episode list before you count any new episode.

- You verify each new .md file by reading its first line, which carries the title, episode count, date, place and file name in the form 檔名：CODE-PAGE. Use scripts/check_stubs.py to flag empty, alert and no-transcript files first. It prints one verdict per file and exits non-zero when any file is flagged.

- You treat an empty file, a zero byte file, a 128-byte alert page or a one-line no-transcript page as a skipped episode, and you record the skip in wiki/log.md only.

- You exclude every skipped episode from wiki pages, tables, manifests and category counts.

- You update the affected source page reference table and the manifest for each real new episode, and you append a sync entry to wiki/log.md in the form `## [YYYY-MM-DD] sync|...`.

- You give a new series no source page in a sync pull request, because writing its summary and key teachings belongs to a separate human-reviewed ingest workflow.

- You do not update category or topic page series counts in a sync, and you note that staleness in log.md and in the pull request.

- You open a pull request using the body template in assets/sync-pr-template.md, and you never merge it, because the user merges.

- You report a week with no changes in one line and you open no pull request.

## Verification rules

- The full verification and pull-request rules live in references/verification.md. Read it before you push or open a pull request.

- You sweep the repo for the same empty or alert stub pattern whenever one stub appears in a new batch, before you declare the sync complete.

- You inspect a large catalog diff for reordering and timestamp noise, and you confirm that no old episode changed or disappeared before you push.

- You verify a rename or a move by comparing file contents with a hash rather than by trusting the file name alone.

- You verify the pull request file list against the local change set so the added, modified and deleted counts match exactly.

- You confirm the local change set is still intact before you retry a push that failed or timed out, and you do not rederive the change set blindly.

- You ask the user before you delete anything already on the main branch, even when the same defect class is clear.

- After the user merges, you verify the merged head, the updated counts, the presence of the last real episode and the absence of the removed files, and then you reset the local clone to the merged head.

## Push mechanics

- You push only through the GitHub connector, because local git has no GitHub credential on this machine.

- You read /opt/hatch/connectors/github/references/snapshot-push.md before you create a branch or push local files.

- You push in chunks of about 4 MiB each, and you record each confirmed chunk SHA plus its paths in ~/workspace/hwadzan.muse-github-snapshot-sync.json.

- You list non-ASCII paths with `git -c core.quotepath=false` and you write the paths file NUL-delimited, so Chinese file names survive the round trip. Build the paths file with scripts/build_paths_file.py (`--status` to include untracked new transcript files). It excludes .pdf files, missing files and non-UTF-8 files, enforces the 2000-file / 16 MiB snapshot limits, and always writes a trailing NUL.

- You verify pushed files on the branch with ref refs/heads/<branch>, because get_file_contents ignores the branch argument.

- You expect each connector write to need a fresh user approval card, and you never retry a timed-out approval until the user asks you to.

## What never to do

- You never push a .pdf file, and you leave its reference link empty until another upload route exists.

- You never merge a pull request yourself.

- You never invent metadata, and you leave a field blank when the raw first line is missing it rather than guessing it.

- You never quote a transcript you have not read, and you never paraphrase a quote and present it as verbatim.

- You never guess a media type, and you take mp3 and mp4 availability only from the category JSON flags.

- You never create a concept page for a one-off mention, and you create one only when a term is central and recurs across sources.

- You never let a routine sync apply a deep-read summary automatically, and you keep such a summary as a separate draft for user approval.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for reading the repo, creating branches, pushing file snapshots and opening pull requests.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [amtb.tw](https://www.amtb.tw/) for the hwadzan source catalog, which fetch.py pulls with scope=hwadzan, and for checking an episode list when a plain fetch returns nothing.

## Alternatives for better results

- You reuse the local clone and run the sync tools incrementally instead of downloading the full repo again for a routine run.
