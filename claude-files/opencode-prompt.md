---
title: "opencode-prompt"
description: Write one OpenCode prompt for David to relay, in plan or build mode
argument-hint: <plan|build> <task>
doc-id: "mb-3c24ec21"
updated: "2026-11-30"
type: record
aliases: ["mb-3c24ec21"]
---
# OpenCode prompt

Input: $ARGUMENTS

## Rules
- Settle every open point first. No prompt while questions remain.
- Prefer a WSL terminal command if it can do the job. Say so instead of writing a prompt.
- OpenCode agents never commit or push. A write outside the project folder or network access needs a grant line David runs: `mg-grant --path <folder> --count N` or `net-grant --domain <domain> --count NN`.
- Agent stops after one failed fix attempt and reports. No experimenting. Never edits shared tools.
- Project context and project-library-global are law. On conflict or gap: stop and ask.

## Output format
1. **Where:** OpenCode web UI, project `<path>`, agent Plan or Build.
2. **Prompt** in one code block, starting `MODE: PLAN` or `MODE: BUILD`, containing:
   - Objective (one line).
   - Files to read (full paths).
   - Exact actions, numbered.
   - Files it may write (full paths). Nothing else.
   - Stop conditions.
   - Report format: files changed, checks run, result, problems.
3. **Then:** "Return OpenCode's full reply to Claude."
