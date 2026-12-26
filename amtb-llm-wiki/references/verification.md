# Verification and pull-request rules

Standalone version of the shared wiki-sync verification rules, adapted
for the AMTB wiki. Read this before verifying and pushing a sync.

## Verify each episode against its source

- Compare the source catalog count against the amtb.tw episode list
  before counting any new episode. Carry the catalog counts into the
  check and verify the highest episode number the page actually lists.
- Spot-check the first line of each new `.md` file for title, episode
  count, date, place, and file name.
- Check that the `raw-manifest.md` counts moved as expected.
- Run `scripts/check_stubs.py` on new episode files: it flags empty
  files, 128-byte "無檔案或沒有權限" alert pages, and one-line
  "無文字稿" pages. Anything flagged is a skipped episode, not a real
  one.
- Distinguish a real episode without a transcript from a nonexistent
  episode by checking whether the source site lists that episode number.
- A JavaScript catalog page that returns nothing to a plain text fetch
  needs a live browser read; record the total count and the highest
  episode number the page actually lists.

## Skipped episodes

- An empty markdown file, a zero-byte file, or a download holding only
  a no-file / no-permission alert is a skipped episode, never a real one.
- Per the user decision of Oct 27, 2026: skip any episode whose `.doc`
  or `.pdf` is the 128-byte "無檔案或沒有權限" alert page or whose `.md`
  would be empty. Delete such a skipped episode locally, never count it,
  never push it, and record the skip in `log.md` only.
- Use exact episode ranges for deletions. Never use a prefix glob: a
  glob once deleted tracked files by mistake.
- Keep `.pdf` files local-only; the connector rejects non-UTF-8 content.
  Push `.doc` files with the sync; they are Word HTML in valid UTF-8.
- List `himp4` only in new reference rows: `mp3` links return 404
  site-wide while `himp4` works. Take media types from the category
  JSON flags; never guess them.

## Sweep the same defect across the repo

- Whenever one stub appears in a new batch, search the existing repo
  for the same empty or alert stub pattern before declaring the sync
  complete.
- Inspect a large catalog diff for reordering and timestamp noise and
  confirm that no old episode changed or disappeared before pushing.
- Verify a rename or a move by comparing file contents with a hash,
  rather than by trusting the file name alone.

## Publish through a reviewed pull request

- Open a branch and a pull request for the sync and leave it for the
  user to merge. Never merge a pull request yourself.
- Build the paths file for the push with
  `scripts/build_paths_file.py --status` (untracked files included,
  `.pdf` and non-UTF-8 files excluded). Pass non-ASCII paths with
  `git -c core.quotepath=false` and NUL-delimited paths files.
- Verify the pull request file list against the local change set so the
  added, modified, and deleted counts match exactly.
- Confirm the local change set is still intact before retrying a push
  that failed or timed out; do not rederive the change set blindly.
- Present deletions from an already merged branch to the user for
  approval separately from deletions in an unmerged pull request. Ask
  the user before deleting anything already on the main branch, even
  when the same defect class is clear.
- Each connector write needs a fresh user approval card. Never retry a
  timed-out approval until the user asks.
- A month with no changes is reported in one line; no pull request is
  opened.
- After the user merges, verify the merged head, the updated counts,
  the presence of the last real episode, and the absence of the removed
  files, then reset the local clone to the merged head.
- If a previous sync pull request is still open, report one line naming
  its number and stop. Create the next sync branch from current main
  only after the previous pull request merges.
