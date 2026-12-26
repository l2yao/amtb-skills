# Verification before a sync push

Read this before any push from a xiuliuhe weekly sync. It is the xiuliuhe
adaptation of the shared wiki-sync verification rules.

## Verify each episode against its source

- Compare the new catalog counts against the source site's own episode
  list (m.xiuliuhe.org, or the API walk in `catalog.json`) before counting
  any new episode. Check the highest episode number the source actually
  lists, not just the total.
- Xiulinhe keeps episodes with no transcript as stub pages (see
  `references/media-and-stubs.md`). Distinguish a real episode without a
  transcript from a non-existent episode by checking whether the source
  lists that episode number; only the former gets a stub page.
- A zero-byte file, or a download that contains only a "no file / no
  permission" alert, is a skipped episode, not a real one and not a stub.
  Record it in the sync log only; exclude it from wiki pages, tables,
  manifests, and category counts.

## Sweep the same defect across the repo

- Whenever one stub (or one empty/alert file) appears in a new batch,
  search the whole repo for the same pattern before declaring the sync
  complete. Use `scripts/count_stubs.py` for the stub sweep.
- Inspect a large `catalog.json` diff for reordering and timestamp noise
  and confirm that no old episode changed or disappeared before you push.
  Reordering from the API walk is noise; a changed or missing episode is
  not.
- Verify a rename or a move by comparing file contents with a hash, not by
  trusting the file name alone.
- Present deletions from an already merged branch to the user for approval
  separately from deletions in an unmerged pull request. Ask the user
  before deleting anything already on main, even when the defect class
  is clear.

## Publish through a reviewed pull request

- Open a branch and a pull request for the sync and leave it for the user
  to merge. Never merge it yourself.
- Verify the pull request file list against the local change set so the
  added, modified, and deleted counts match exactly.
- Confirm the local change set is still intact before you retry a push
  that failed or timed out; never rederive the change set blindly.
- After the user merges, verify the merged head, the updated counts, the
  presence of the last real episode, and the absence of any removed
  files, then reset the local clone to the merged head.
- A week with no changes gets a one-line report and no pull request.
