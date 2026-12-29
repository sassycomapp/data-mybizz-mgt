---
title: "plan-feature"
description: Scope one Mybizz feature by its register number, to docstd-feature-scoping
argument-hint: <f-nnn>
doc-id: "mb-cff98d10"
updated: "2026-12-23"
type: record
aliases: ["mb-cff98d10"]
---
# Plan feature

Input: $ARGUMENTS (a feature number from the feature register, for example `f-031`).

## Authority

Follow `C:\dev\project-library-global\docs-standard-global\docstd-feature-scoping.md` step by step. Where each fact lives is set by `docstd-feature-organisation.md` in the same folder. The operation's state and next action are in `C:\dev\project-library-global\planned-work\scoping-operation.md`.

## Run

1. Read the feature's row in `C:\dev\project-library-global\docs-platform\project-suite-scope\mybizz-feature-register.md`: its home folder, its parts, and which products use or adapt it.
2. Run the steps of `docstd-feature-scoping` section 3, in order: open, gather, conflicts and gaps, questions, drafts, adaptations, second copies.
3. Stop at the approval step and reply with:
   - **Feature:** number, name, home folder, products (max 5 bullets).
   - **Conflicts and gaps:** numbered, each with its fix.
   - **Questions:** intent only, numbered, each with a recommendation and its reason.
   - **Change list:** a table of repository, file and exact change; drafts in `C:\temp\scoping-drafts\f-nnn\`.
4. Write nothing into a repository until David approves the change list. Then finish steps 9 and 10.
