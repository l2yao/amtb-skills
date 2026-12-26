---
name: xiuliuhe-llm-wiki
description: "Maintain the xiuliuhe LLM wiki of 修六和 and 刘素云 teachings, from weekly sync through a reviewed pull request."
compatibility: "Requires the Muse GitHub connector and a local clone of github.com/l2yao/xiuliuhe; scripts need Python 3.10+."
metadata:
  wiki-repo: "https://github.com/l2yao/xiuliuhe"
  source-site: "https://m.xiuliuhe.org"
---

# Xiuliuhe LLM Wiki

## What this wiki is

- Your first job is to read and understand this wiki and answer questions from it, and your second job is to keep it current through the weekly sync.

- You maintain a wiki of the teachings of 修六和 and 刘素云老师, cloned from the public site m.xiuliuhe.org through its public REST API at `https://m.xiuliuhe.org/api/`.

- The wiki sits between the reader and the raw corpus, so you extract durable insight from the transcripts instead of duplicating them.

- All wiki page content is Simplified Chinese, with Traditional variants tolerated for titles such as 《無量壽經》.

- Never auto-translate sources and quote sparingly.

- Check `~/MEMORY.md` and the goal run logs for the current baseline before you trust any count in this skill.

- As of Dec 21, 2026 the catalog held 37 albums and 396 episodes, the manifest held 36 albums and 396 episodes, and 105 of the 396 doc files were stubs with 291 holding real text.

- Episodes with no transcript upstream are kept as stub pages with metadata only and body `<p>暂无</p>`.

- Never invent transcript content for a stub and never drop a stub for being empty.

- Record stub counts in the log so the next run can see them. Count them with `scripts/count_stubs.py` (see `references/media-and-stubs.md` for the stub convention).

## Read and understand this wiki

- Start every question at `wiki/index.md`, then follow the category page and the album source page, then the per-episode reference table, then the raw transcript under `doc/`.

- Read `references/reading-guide.md` before you answer a question, since it holds the full reading workflow, the exact search patterns, and a worked example verified against the real files.

- A source page gives you the album in brief through its 概要 and 重点, and the raw transcript under `doc/` is the evidence you quote from.

- Quote the transcript sparingly and verbatim, and cite every claim with the repo citation form such as `〔PC-046-0001〕`.

- Check that a claim is actually in the corpus before you state it, and say plainly when the corpus does not contain it.

- Trace a concept across albums through the concept pages under `wiki/概念/` and the wikilinks on each source page.

- Treat a stub page as an episode with no transcript yet, never as missing, and never invent text for it.

- File a durable answer as an answer page under `wiki/问答/`, update `index.md`, and append a `query` or `answer` entry to `log.md`.

## Repo layout and tools

- Work in the local clone at `~/workspace/xiuliuhe`, which tracks the remote repo `l2yao/xiuliuhe` on GitHub.

- Read `AGENTS.md` in the repo root first at the start of every session, since it is the schema for the whole wiki.

- Read `wiki/SCHEMA.md` before you write or change any wiki page, since it holds the exact page templates.

- The repo holds `catalog.json` at the root, raw transcripts under `doc/影音/<类别>/<相簿>/<NUM>.md`, and wiki pages under `wiki/`.

- The wiki also holds `wiki/index.md` as the content catalog, `wiki/log.md` as the append-only activity log, and `wiki/raw-manifest.md` as the generated catalog of raw albums.

- The sync tools live in `wiki/tools/` and are `api_client.py`, `fetch_catalog.py`, `download.py`, and `gen_manifest.py`.

- The API walk goes categories, then albums, then episodes, then transcripts, and `fetch_catalog.py` writes the result to `catalog.json`.

- There are two top-level categories, 无量寿经 and 专题讲演, and an album is one teaching title such as 《無量壽經》複講第三回 or 智海拾零.

- Each episode carries a code such as `PC-034-0001`, and the first two segments of the code form the series prefix used for reference links.

- Every raw page first line is metadata in the form `题目　　（共N集｜第N集）　　日期　　档名：NUM`.

- Build media links only through the URL builders in `wiki/tools/api_client.py`, and never hand-build a media URL.

- The media hosts are `https://s.liuhejing.cc/` as primary and `https://d.liuhejing.cc/` as backup. See `references/media-and-stubs.md` for the host and asset details.

- Never hand-edit anything under `doc/`, and change it only through the sync tools.

- Never invent metadata, and leave a field blank when the raw line is missing it.

## Weekly sync

- Sync weekly on Mondays at 09:45 Toronto time, after the Muse weekly quota reset at 09:24.

- Before you start, check whether the previous sync pull request is still open.

- If a previous sync pull request is still open, report one line saying you are waiting on its merge and stop.

- Run the sync from the repo root with these three commands in order.

```
python wiki/tools/fetch_catalog.py
python wiki/tools/download.py
python wiki/tools/gen_manifest.py
```

- `download.py` is incremental, so rerunning it only fetches episodes not already on disk.

- Use `python wiki/tools/download.py --only <prefix>` to target one album or series, and `--dry-run` to preview without fetching.

- Compare the new catalog counts against the old ones by episode number, title, and date.

- Treat reordering inside `catalog.json` from the API walk as noise, and confirm that no old episode changed or disappeared before you push.

- Albums with zero episodes after junk filtering get no doc folder and are not ingested, and 公告 is the known case.

- Catalog dates are sometimes the placeholder 1970-01-01, so take real dates from the transcript body headers and note that on the page.

- Flag duplicate transcript bodies under different titles or dates in the pull request, and leave them untouched.

- If the week has no changes, report one line and open no pull request.

- Create each sync branch from current main only after the previous sync pull request has merged.

## Ingest a new album

- Read `wiki/raw-manifest.md` and `wiki/index.md` first to find the album and check what already exists.

- Read the album source pages, starting with the first episode.

- A genuinely new album gets one source page per `wiki/SCHEMA.md`, with 概要 and 重点 cited to episode codes plus a full per-episode reference table.

- Never omit episodes from the reference table, and keep the full table even when it grows long.

- Existing albums get counts and tables only, and you never rewrite their 概要 and 重点 in a routine sync.

- Keep a deep-read summary as a separate draft for user approval, and never let a routine sync apply it automatically.

- Create or update concept pages only for terms that are central and recur across many albums, and skip one-off mentions.

- Update the category page when the album adds structure, update `index.md`, and append an entry to `log.md`.

- Every `log.md` entry starts with `## [YYYY-MM-DD] type|detail`, with types such as ingest, query, answer, lint, and schema.

- Prefer updating existing pages over creating new ones, and keep every page focused.

- Split a long page when it exceeds roughly 150 lines, except for the per-episode reference table, which is exempt from the line limit.

- Cite a specific album as `〔PC-034〕` and a single episode as `〔PC-046-0001〕`, and link album titles with Obsidian-style wikilinks such as `[[智海拾零]]`.

## Verify before you push

- Read `references/verification.md` and follow its verification rules before any push.

- Verify the new counts against the source site episode list, and check the highest episode number the source actually lists.

- Spot-check a new `.md` first line, and confirm `git status` under `doc/` shows only the expected new files.

- Sweep the repo for the same empty or alert stub pattern whenever one stub appears in a new batch, before you declare the sync complete.

- Verify a rename or a move by comparing file contents with a hash rather than by trusting the file name alone.

- Ask the user before you delete anything already on the main branch, even when the defect class is clear.

- Confirm the local change set is still intact before you retry a push that failed or timed out, and never rederive the change set blindly.

- Verify the pull request file list against the local change set so the added, modified, and deleted counts match exactly.

## Push through a pull request

- Push only through the GitHub connector, since local git has no GitHub credential.

- Create the branch with `/opt/hatch/bin/github call-tool` using the `create_branch` tool, and name it `sync-YYYY-MM-DD`.

- Push the files with `/opt/hatch/bin/github push-files` using `--owner l2yao --repo xiuliuhe --branch <branch> --message <message> --source-dir <source-dir> --paths-file <paths-file>`.

- Build the paths file with `scripts/build_paths_file.py` (or, by hand, with `git -c core.quotepath=false` so non-ASCII paths stay readable, writing the paths NUL-delimited relative to the source dir).

- Open the pull request with `/opt/hatch/bin/github call-tool` using the `create_pull_request` tool. Use `assets/sync-pr-template.md` for the pull request body.

- Verify the pushed files on the branch with `ref` set to `refs/heads/<branch>`, because `get_file_contents` ignores the branch argument.

- Open the pull request and never merge it, since the user merges.

- Each connector write needs a fresh user approval card, and a timed-out approval must never be retried until the user asks.

- After a timeout or an uncertain write, inspect the current state before trying again, because the first attempt may have succeeded.

## After the user merges

- Verify the merged head, the updated counts, the presence of the last real episode, and the absence of any removed files.

- Reset the local clone to the merged head with `git fetch origin` followed by `git reset --hard origin/main`.

- Report the merge verification in one short summary with the new counts.

## Never do

- Never push to local main, and never merge a pull request yourself.

- Never hand-edit anything under `doc/`, and never invent transcript content or metadata.

- Never drop stub pages for being empty, and never rewrite an existing album 概要 or 重点 in a routine sync.

- Never open a pull request for a week with no changes, and never start a sync while a previous sync pull request is still open.

- Never trust catalog ordering or a catalog total without checking episode numbers, titles, and dates.

- Never retry a timed-out connector approval until the user asks.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for reading repo files and pull requests, creating branches, pushing files, and opening pull requests.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [m.xiuliuhe.org](https://m.xiuliuhe.org/) for the source teachings and the public API the sync tools walk.

## Alternatives for better results

- Reuse the local clone and run the sync tools incrementally instead of downloading the full repo again for a routine run.

- Keep a deep-read summary as a separate draft for user approval and do not let a routine sync apply it automatically.
