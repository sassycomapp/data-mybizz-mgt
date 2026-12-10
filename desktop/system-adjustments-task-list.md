---
title: "system-adjustments-task-list"
doc-id: "mb-4c7e19a2"
updated: "2026-12-10"
---
# System Adjustments — Task List

The checklist of the system adjustments David approved on 2026-11-25: currency, data tables, the Clause Builder, Mybizz Enterprise, the referral credit, the homes of project, marketing and business documents, and GBrain enforcement. Part 1 holds every decision and fact the work needs. Part 2 is the checklist.

**How the list is worked**

- Claude does every item except group H.
- Before each group, Claude lists every file of the group and the exact change in each, and waits for David's express approval. After approval Claude makes the changes, pushes them, and gives David the pull command.
- A finished item keeps its place and is prefixed with "Done". No item is ever removed.
- Claude reads the live repositories before changing anything and confirms each file's state with a read-only check first.
- Groups run in order: A, B, C, D, E, F, G, I. Claude never works in auto mode.

---

# Part 1 — Decisions and Facts

## 1. Mybizz and its projects

- One company: Mybizz-Live, called Mybizz. Three projects: `mb-3-cs` (Mybizz CS) in active development; `mb-1-fda` (Mybizz FDA) in advanced context planning; `mb-4-ecom` (Mybizz Shop) mostly scoped, context not worked out.
- Mybizz FDA launches first; Mybizz CS is developed first; Mybizz Shop waits until both are running.
- Mybizz CS and Mybizz Shop are platforms. Mybizz FDA is a tool, a subset of either platform; Mybizz CS has FDA built in and Mybizz Shop will likely have it too.
- Architecture, design principles, marketing plans and materials and business plans are kept as common as possible across all apps.
- A project library holds only what is canonical to building that application. Marketing lives in `C:\data-mybizz-mgt\marketing`; business planning and documentation in `C:\data-mybizz-mgt\business`; both cover every app and may hold a subfolder per app. Documents still in a project library that belong to marketing or business are moved to their homes as the work proceeds.
- `marketing/mybizz-live-marketing-plan.md` is the one marketing plan for every product. Product material is kept per product in `marketing-plan.xlsx` (Roll sheet) and `marketing/scripts/`.
- Division of work: Claude is lead engineer, designer and architect and does every document and schema change, including `anvil.yaml` through the `anvil-yaml` skill (OpenCode build mode or WSL). David does only the Resolve step in anvil.works and decides intent.
- Security: minimum permissions. A connector is added only when a need is agreed with David.

## 2. Currency (all Mybizz apps)

Moved to `C:\data-mybizz-mgt\desktop\financial-system-redevelopment\temp\pre-financial-system-notes.md`.

## 3. Clause Builder (all Mybizz apps)

- Three tables: `policies` (one row per policy: name, version, published date, page address, active), `policy_clauses` (one row per clause of the client's policies: policy link, category, title, clause text, sort order, active, `feature_key` for cookie clauses tied to maps, video or payments), `clause_library` (Mybizz's suggested clauses, read-only to the client, updated by Mybizz releases).
- Every policy is shown in one display form (`PolicyPage`), one policy at a time.
- The client creates a policy by naming it, then picks suggested clauses (each pick is copied into the client's policy) or writes clauses of their own. Every clause in a client's policy can be edited, switched off, reordered or deleted.
- Mybizz suggests; the client decides. Policies are optional.
- Onboarding requires only the switch by which the client acknowledges responsibility for the business's policies. No policy has to be published before go-live. The footer and consent links show only published policies.
- Publishing raises the policy's version, keeps a copy at `legal/{policy}/v{version}.html` in R2, and consent records (kept 7 years) point to the version.
- `privacy_policy`, `t_and_c` and `cookie_policy` (Mybizz CS) and `returns_policy` and `delivery_policy` (Mybizz Shop) are replaced by these three tables. Mybizz Shop's returns and delivery policies are seeded suggestions.

## 4. Mybizz Enterprise (common to Mybizz CS and Mybizz Shop)

Moved to `C:\data-mybizz-mgt\desktop\financial-system-redevelopment\temp\pre-financial-system-notes.md`.

## 5. Referral credit

Moved to `C:\data-mybizz-mgt\desktop\financial-system-redevelopment\temp\pre-financial-system-notes.md`.

## 6. Verified state on 2026-11-25

- `mb-3-cs` app1: PDLF Steps 17 to 22 complete (C22 closed out, `mb-3-cs-project-library` commit `fd926a7`); Step 23 waits for groups A to G.
- Currency verified state (display currency references and the 2026-11-24 migration): moved to `C:\data-mybizz-mgt\desktop\financial-system-redevelopment\temp\pre-financial-system-notes.md`.
- `pdlf-todo.md` section G4: items 1–3 (marketing-plan links, brand statement) open; item 4 wrongly gives line 303 and says every other file is done.
- Links to the old marketing plan: `mb-3-cs-concept.md` line 562 and `brand-profile.md` line 14.
- Brand statement: "One platform. One price. You own it." on `brand-profile.md` lines 23 and 319, a similar wording on line 168; the approved statement is "One platform. One price. Your customers. Your data." (`marketing/brand-assets/profile-texts.md`).
- The brand profiles (`mb-3-cs-project-library/docs-local/brand-profile.md`, `mb-1-fda-project-library/docs-local/brand-profile.md`) mix marketing sections with app design sections (sections 12–20 of the Mybizz CS profile: visual identity, colour, typography, layout, interaction, public website, content presentation, customer experience).
- The PRD template theming row is corrected to the m3-custom-theme law (`project-library-global` commit `43a061a`).
- The Anthropic API key is renewed and the old key removed, including from `~/.bashrc`.
- The `project-template` repository holds no currency or policy material.
- Cupcake rule `cup-block-anvil-yaml-writes.rego` blocks every OpenCode agent write to `anvil.yaml` (`mybizz-config-docs/cupcake/cupcake-config.md`). Item 8 needs a route that Cupcake allows, confirmed before item 8 starts.

## 7. GBrain

- GBrain runs on David's PC and is connected to OpenCode as an MCP server (`mcp.gbrain` in `~/.config/opencode/opencode.jsonc`; `mybizz-config-docs/gbrain/gbrain-config.md`). `pdlf/app-factory/pdlf-build-plan.md` and `mb-3-cs-project-library/AGENTS.md` require a GBrain search first; nothing enforces it.
- Claude runs in Anthropic's cloud and cannot reach GBrain. GBrain's content is David's documentation repositories, including the facts and memories `mb-submit-memory` files into them, all on GitHub. At the start of every session Claude clones the documentation repositories and searches them. For content that exists only on the PC, the relay repository `mb-gbrain-searches` is the route (Claude writes a query file; David runs `bash /mnt/c/mybizz/mb-gbrain-searches/scripts/run-search.sh {name}` in WSL; Claude reads the results from GitHub).
- Every OpenCode prompt Claude writes opens with the exact GBrain search to run.

---

# Part 2 — Checklist

## A. Currency: books at the day's exchange rate

Moved to `C:\data-mybizz-mgt\desktop\financial-system-redevelopment\temp\pre-financial-system-notes.md`.

## B. Data tables

6. mb-3-cs `authoritative-schema.md` and `schema-migration-log.md`: replace `privacy_policy`, `t_and_c` and `cookie_policy` with `policies`, `policy_clauses` and `clause_library`.
7. mb-4-ecom `authoritative-schema.md` (sections 13 to 26): the same three policy tables, also replacing `returns_policy` and `delivery_policy`.
8. Moved to `C:\data-mybizz-mgt\desktop\financial-system-redevelopment\temp\pre-financial-system-notes.md`.

## C. Clause Builder

9. `specifications-global/spec-legal-documents-and-consent.md` and `adr-global/adr-legal-policy-responsibility-acknowledgement-and-clause-builder-architecture.md`: the design of Part 1, section 3.
10. Remove the rule that policies must be published before go-live; onboarding asks only for the responsibility acknowledgement switch. Files: the legal spec, `pol-common-aspects-for-mybizz-anvil-applications.md`, `test-suite/ts-conformance-checks.md`, ticket 40, `GLOSSARY.md`, both design docs and the locked copies B12, B14, B15, B16.
11. Screen requirements: `ClauseBuilder`, `PolicyEditorForm`; `PrivacyPolicyPage`, `TermsConditionsPage` and `CookiePolicyPage` become one `PolicyPage`; `FooterComponent` shows only published policies.
12. Align with the new tables: `custom-component-requirements-matrix.md`, `DESIGN.md`, the SRS, ticket 12, `mb-3-cs-architecture-reference.md`, `adr-local/adr-schema-scope-reduction.md`, the locked copies C17 and C20.

## D. Mybizz Enterprise (common to Mybizz CS and Mybizz Shop)

Moved to `C:\data-mybizz-mgt\desktop\financial-system-redevelopment\temp\pre-financial-system-notes.md`.

## E. Referral credit

Moved to `C:\data-mybizz-mgt\desktop\financial-system-redevelopment\temp\pre-financial-system-notes.md`.

## F. Project library, marketing and business

19. Done: Merge the Mybizz CS and Mybizz FDA brand profiles into one `data-mybizz-mgt/marketing/mybizz-brand-profile.md` with a section per product.
20. Done: Move the design sections of the brand profiles into each app's `DESIGN.md`; create `DESIGN.md` for Mybizz FDA.
21. Done: Move `mb-3-cs-project-library/docs-local/strategy/positioning-strategy.md` and `pricing-strategy.md` to `data-mybizz-mgt/business/mybizz-cs/`.
22. Check every concept document (`mb-3-cs-concept.md`, `mb-1-fda-concept.md`, `mb-4-ecom-concept.md`) for business or marketing content and move any found.
23. Done: G4.1 and G4.2: point the go-to-market link in `mb-3-cs-concept.md` to `marketing/mybizz-live-marketing-plan.md`; repair every link the moves break (the 11 files that link the brand profiles).
24. Done: G4.3: the brand statement becomes "One platform. One price. Your customers. Your data." in the brand profile.
25. Done: Delete `data-mybizz-mgt/marketing/mybizz-cs-marketing-plan.md`.

## G. PDLF records

26. `pdlf/pdlf-library/docs-local/pdlf-todo.md`: close G4.1 to G4.4; add the master-template items (local currencies, the policy tables, Mybizz Enterprise).
27. PDLF Step 23 (design review) for mb-3-cs app1.

## H. David

28. Resolve in anvil.works after item 8.
29. In claude.ai, set each connector already in use to ask for approval before acting.

## I. GBrain enforcement for OpenCode

30. Add a Cupcake rule (global policy folder `~/.config/cupcake/policies/opencode/`, recorded in `mybizz-config-docs/cupcake/cupcake-config.md`) that blocks any OpenCode file write until the agent has run a GBrain search in that session. First confirm that Cupcake can see earlier tool calls of the session (it evaluates one event at a time); where it cannot, design the equivalent enforcement and record it the same way.
31. Test: an OpenCode session that tries to write before a GBrain search is blocked, and the same write after a GBrain search succeeds. Success is both results seen in the OpenCode web UI.
