---
title: "marketing-script"
description: Write a Mybizz video script (English master) to the house format
argument-hint: <video code, e.g. fda-5 or cs-5> <title> <category>
doc-id: "mb-15f93b08"
updated: "2026-12-08"
type: record
aliases: ["mb-15f93b08"]
---
# Marketing script

Input: $ARGUMENTS

## Read first
1. `/mnt/c/data-mybizz-mgt/marketing/mybizz-live-marketing-plan.md`
2. `/mnt/c/data-mybizz-mgt/marketing/marketing-plan.xlsx` (Roll sheet: task status)
3. Two existing scripts in `/mnt/c/data-mybizz-mgt/marketing/scripts/` of the same category, plus `shared-clip-scripts.md`.
4. `brand-assets/static-assets/presenter-sarah.md` or `presenter-brian.md`.
5. The product's concept doc in its project library, for accurate claims.

## Rules
- Lead with the core pain point. Use the brand statement and descriptor correctly.
- Sarah: marketing and teardowns. Brian: explainer and help.
- Never suggest Mybizz builds custom software or answers enquiries. Write "Mybizz Front Desk Assistant" in full.
- Video-specific intro. Standard outro per category (from `shared-clip-scripts.md`).
- No founder story. No prices unless the plan says so (GBP only).

## File format
- Path: `marketing/scripts/<code>-<title-kebab>.md`; front matter `title`.
- Header: Task, Video (code, category, target length, orientation), Presenter, Aimed at, Purpose, App screens.
- `## Intro (<presenter> on camera, Google Flow, 8 s)`
- `## Narration` with `**Scene N — <name>**`, then `*On screen: ...*`, then narration text.
- `## Outro`.

## Finish
- Give word count and estimated length at Kokoro pace 0.85.
- Ask approval to write the file. After approval, run `/marketing-translate`.
