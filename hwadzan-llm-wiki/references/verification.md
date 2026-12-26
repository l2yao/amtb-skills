# Verification and pull-request rules

Read this before you push or open a pull request for a hwadzan sync.

## Verify each episode against its source

- Compare the source catalog count against the source site's own episode
  list before you count any new episode. A catalog `numbers` field can be
  inflated by alert stubs past the last real episode.
- Treat an empty file, a zero-byte file, a 128-byte alert page, or a
  one-line 無文字稿 page as a skipped episode, never a real one. Use
  `scripts/check_stubs.py` to flag them; it prints one verdict per file
  (ok / empty / alert / no-transcript) and exits non-zero when any file is
  flagged.
- Distinguish a real episode without a transcript from a non-existent
  episode by checking whether the source site lists that episode number.
- Record a skipped episode in the sync log (`wiki/log.md`) only. Exclude
  it from wiki pages, tables, manifests and category counts.
- Check a JavaScript catalog page through a live browser read when a plain
  text fetch returns nothing, and record the total count and the highest
  episode number the page actually lists.

## Sweep the same defect across the repo

- Search the existing repo for the same empty or alert stub pattern
  whenever one stub appears in a new batch, before you declare the sync
  complete. One stub usually means more of the same class nearby.
- Inspect a large catalog diff for reordering and timestamp noise, and
  confirm that no old episode changed or disappeared before you push.
- Verify a rename or a move by comparing file contents with a hash rather
  than by trusting the file name alone.
- Present deletions from an already merged branch to the user for approval
  separately from deletions in an unmerged pull request. Never delete
  anything already on main without asking first, even when the same defect
  class is clear.

## Publish through a reviewed pull request

- Open a branch and a pull request for the sync and leave the pull request
  for the user to merge. Never merge it yourself. Use the body template in
  `assets/sync-pr-template.md`.
- Verify the pull request file list against the local change set so the
  added, modified and deleted counts match exactly.
- Confirm the local change set is still intact before you retry a push
  that failed or timed out; do not rederive the change set blindly.
- After the user merges, verify the merged head, the updated counts, the
  presence of the last real episode and the absence of the removed files,
  then reset the local clone to the merged head.
- A week with no changes reports one line and opens no pull request.
