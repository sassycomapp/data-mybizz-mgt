---
title: "task-spec-sheet"
description: Create or update a documentation suite (explainer, config, reference, learnings) for a marketing or business subject
argument-hint: <subject>
doc-id: "mb-6ead75e7"
updated: "2026-12-08"
type: record
aliases: ["mb-6ead75e7"]
---
# Documentation suite

Subject: $ARGUMENTS

## Rule
- Facts are filed by kind, never by task. Every fact has one home; other documents link to that home.
- Check first whether a suite or document for this subject already exists. Update it; never create a duplicate.

## Kinds of document
- **explainer**: what the subject is, how it works, why it is built this way, what has to happen.
- **config**: the current state: what is installed or set up, where, which version, which settings.
- **reference**: the procedures, step by step, with full commands starting with `cd`, each labelled WSL terminal / browser / OpenCode, each with what counts as success.
- **learnings**: faults met, each with the rule that follows.
- A small subject needs only the kinds it has facts for. A large subject gets a folder in `marketing/` with documents named `<subject>-explainer.md`, `-config.md`, `-reference.md`, `-learnings.md`.

## Never in these documents
- Task status or progress: that is recorded only on the Roll sheet of `marketing-plan.xlsx`.
- Passwords, keys or recovery codes: those are kept only in David's password manager.
- History, "changed from", open questions, or the words "we", "our", "you".

## Location and format
- Marketing: `/mnt/c/data-mybizz-mgt/marketing/<subject>/`, lowercase kebab-case names. Front matter `title` only; the commit hook adds `doc-id` and `updated`. Links are written `[[name]]`.
- Zero-cost tools only.

## Finish
- Show the approval table (file, path, new or replaces). Write only on approval.
