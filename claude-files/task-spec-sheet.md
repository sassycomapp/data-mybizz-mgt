---
title: "task-spec-sheet"
description: Create or update a task spec sheet for a marketing or business task
argument-hint: <task name> [task number in marketing-plan.xlsx]
doc-id: "mb-6ead75e7"
updated: "2026-11-30"
---
# Task spec sheet

Task: $ARGUMENTS

## Location
- Marketing: `/mnt/c/data-mybizz-mgt/marketing/task-spec-sheets/<task-name>.md` (lowercase kebab-case).
- Check first whether a sheet already exists. Update the existing sheet; never create a duplicate.

## Required content
- Front matter: `title`.
- Header: Tasks (Video Plan task numbers), Owner (who runs, who writes), Depends on, Tools.
- 1. Result — what exists when done; table of items and values (paths, accounts, settings).
- 2. How It Works — what, how, why, with reasons.
- 3. Set-Up — numbered steps, each labelled WSL terminal / browser / OpenCode, full commands starting with `cd`.
- 4. Record — specifications, paths, credentials, decisions, progress.
- States only what is. No history. Zero-cost tools only.

## Finish
- Show the approval table (file, path, new or replaces). Write only on approval.
