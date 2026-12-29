---
title: "write-files"
description: Write approved files and prepare the commit handover
argument-hint: <approval reference, e.g. items 1-6>
doc-id: "mb-a1c5bf66"
updated: "2026-11-30"
type: record
aliases: ["mb-a1c5bf66"]
---
# Write files

Approved: $ARGUMENTS

## Steps
1. Re-list the approved table (repo, full path, exact change). Confirm the table matches what David approved. Stop on any difference.
2. Read each target file's real state first (read-only).
3. Write each file as a complete replacement under its exact name. No `.bak`, no renames.
4. Every fact changed: update every document stating that fact, in the same task.
5. Verify: re-read each written file; run any checks the repo defines.
6. Report: table of file, path, new or replaces, verified yes/no.
7. Commit handover:
   - Documentation repos: David runs `commit-all.sh` in the WSL terminal. Give the full command starting with `cd`.
   - Anvil code repos (`master`): David runs `gcp` in the repo folder.
   - Claude commits or pushes only after stating repo, files and change and getting express permission now. Never during an OpenCode close-out.
