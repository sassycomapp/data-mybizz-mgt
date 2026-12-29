---
title: "review-output"
description: Assess OpenCode, Anvil agent or Gemini output against intent and source files
argument-hint: <what was asked, or paste the output>
doc-id: "mb-4da217b7"
updated: "2026-11-30"
type: record
aliases: ["mb-4da217b7"]
---
# Review output

Context: $ARGUMENTS

## Steps
1. Read the original prompt or task spec the output answers.
2. Read every file the output claims to have changed, at its real state (read-only).
3. Check against: the task scope, project context, project-library-global, CLAUDE.md rules, m3-custom-theme.
4. Check for loops, second-guessing, skipped steps, invented content, scope growth.

## Output
- **Verdict:** pass or fail, one line.
- **Problems** (numbered): what is wrong, file, exact fix.
- **Next step:** one numbered step list (WSL terminal / OpenCode / back to Claude), complete.
