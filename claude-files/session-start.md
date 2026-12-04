---
title: "session-start"

description: Load the full working context before any reply in a new session
argument-hint: [project or topic, e.g. mb-3-cs, marketing, pdlf]

doc-id: "mb-9b800795"
updated: "2026-12-04"
---

# Session start

Topic: $ARGUMENTS

## Steps

1. Read `CLAUDE.md` rules. Treat every rule as binding.
2. Read `/mnt/c/mybizz/mybizz-os-docs/os-reference-docs/repo-organization.md`.
3. Read the task lists:
   - `/mnt/c/data-mybizz-mgt/desktop/master-task-list.md`
   - `/mnt/c/data-mybizz-mgt/desktop/system-adjustments-task-list.md`
   - `pdlf-todo.md` (locate it under `/mnt/c/pdlf`) "[[[pdlf:pdlf-library/docs-local/pdlf-todo]]](C:/pdlf/pdlf-library/docs-local/pdlf-todo.md)"
4. For the topic, read the relevant repos in full scope, not a few files:
   - App: `/mnt/c/dev/dev-{slug}/{slug}-project-library` (config, reference, explainer, README, docs-local, adr, spec, policy), plus `/mnt/c/dev/project-library-global`.
   - Marketing: `/mnt/c/data-mybizz-mgt/marketing` (plan, `marketing-plan.xlsx`, and the film-production, social-media and web-and-email folders).
   - PDLF: `/mnt/c/pdlf` and `pdlf-library/docs-local/pdlf-user-manual.md`.
5. Run read-only `git status` and `git log -5 --oneline` in each repo touched. Write nothing.
6. Reply in this format only:
   - **State:** where the work stands (max 5 numbered bullets).
   - **Next action:** one line, with time estimate.
   - **Questions:** numbered, intent only, each with Claude's recommended answer and reason. Omit if none.
