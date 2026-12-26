# Verification and pull request rules

Standalone version of the shared wiki-sync verification rules, adapted for
the XWCZ wiki. Read this before you count new episodes or open a sync pull
request.

## Verify each episode against its source

- Compare the catalog count against the live site episode list before you
  count any new episode. A catalog flag alone is never proof: test the
  source live.
- Treat an empty file, a zero-byte file, or a download holding only a
  "no file" / "no permission" alert (無檔案 / 沒有權限) as a skipped
  episode, not a real episode.
- Distinguish a real episode without a transcript from a non-existent
  episode by checking whether the source site lists that episode number.
- Record a skipped episode in the sync log only. Exclude it from wiki
  pages, reference tables, manifests, and category counts.
- Check a JavaScript catalog page through a live browser read when a plain
  text fetch returns nothing, and record the total count and the highest
  episode number the page actually lists.
- Check every new episode file's first-line metadata with
  `scripts/check_episode_metadata.py`. The form is
  `題目 （共N集｜第N集） 日期 檔名：CODE`, with full-width spaces between
  the fields. A file whose first line fails the check is not counted until
  the mismatch is explained.

## Sweep the same defect across the repo

- Search the existing repo for the same empty or alert stub pattern
  whenever one stub appears in a new batch, before you declare the sync
  complete.
- Present deletions from an already merged branch to the user for approval
  separately from deletions in an unmerged pull request.
- Verify a rename or a move by comparing file contents with a hash, never
  by trusting the file name alone.
- Inspect a large catalog diff for reordering and timestamp noise, and
  confirm no old episode changed or disappeared before you push.
- Use exact episode ranges for deletions, never a prefix glob that can
  sweep up tracked files.

## Publish through a reviewed pull request

- Open a branch and a pull request for the sync and leave it for the user
  to merge. Never merge it yourself, and never push straight to main.
- Draft the pull request body from `assets/sync-pr-template.md`.
- Verify the pull request file list against the local change set so the
  added, modified, and deleted counts match exactly.
- Confirm the local change set is still intact before you retry a push
  that failed or timed out. Never rederive the change set blindly.
- Build the push paths file with `scripts/build_paths_file.py` (add
  `--status` when new untracked files are included). The push-files
  operation creates and updates files only: it cannot delete files or
  push binary content, and it rejects a snapshot over 2,000 files or
  16 MiB of UTF-8 content.
- After the user merges, verify the merged head, the updated counts, the
  presence of the last real episode, and the absence of the removed files,
  then reset the local clone to the merged head.
- Report a week with no changes in one line, and open no pull request.
- Expect a fresh user approval card for each connector write. Never retry
  a timed-out approval until the user asks for a retry.
