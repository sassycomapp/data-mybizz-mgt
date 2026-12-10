---
title: "financial-system-audit-report"
updated: "2026-12-10"
doc-id: "mb-ea8ee144"
---

# Financial system audit report

Audit of the financial management system implementation of 2026-12-08, run on 2026-12-09 against the live repositories. The method is the "How to audit" list in `handover-financial-implementation-audit.md`. Reading the devlog top to bottom is not part of that method. The devlog `devlog-1.md` was not altered.

## 1. Result in brief

- Seven of the seven checks ran. Four pass cleanly: schema table counts, schema columns against the accounting specification, the access matrix, and `anvil.yaml`.
- Eight findings need a decision or an action from David (section 9). The two most important are the currency design conflict (finding 5) and the PDLF output file edited by the commit hook (finding 2).
- Stripe Tax Complete is voluntary (finding 1, resolved).

## 2. Check 1: archived originals against live files

1. Archive folders `task-2` to `task-38` hold 157 original files across 34 folders. Folders for tasks 17, 26, 35 and 39 are absent by design (read-only tasks or new files). The folder for task 1 was deleted by David.
2. Each archived file has a live counterpart, except `adr-payment-gateway-configuration-is-a-settings-function-and-is-rbac-governed.md`. That ADR was removed in Task 2 on purpose.
3. Size of each change, original against live file, is small and proportionate for 152 of the 157 files (1 to 30 lines). The largest are `authoritative-schema.md` (task 20: 89 removed, 147 added), `mb-4-ecom-commerce-schema.md` (65 and 39 removed), `spec-integration.md` (task 10: 64 removed, 25 added) and `CurrencyTab-requirement.md` (35 removed, 27 added). These match tasks that the devlog describes as rewrites.
4. The seven implementation commits changed 115 files: 102 have an archived original, 9 are new files, and 4 modified or deleted files have no archived original (findings 2 and 3).

## 3. Check 2: leftover terms and removed ADR names

1. The two superseded gateway names, `Switzerland|European Economic Area` and the five removed ADR names were searched in `project-library-global`, the three project libraries, `pdlf-library`, `business` and `marketing`, outside the excluded areas.
2. Intended mentions (no action): the Gate-16 addendum `b16-financial-realignment.md` (records what was removed); older entries in `schema-migration-log.md`; the five files in `business\mybizz-live\obsolete\`.
3. Unintended mentions: marketing files named a second gateway (finding 4).
4. `local currenc|local_prices` appear in the addendum, the migration log, the glossary "avoid" entry and in PDLF working files dated 2026-11-25 (finding 5).

## 4. Check 3: schema consistency

1. The mb-3-cs schema states 75 tables. The table-group list holds 75 names. 73 have their own heading; `privacy_policy`, `t_and_c` and `cookie_policy` share heading 8.6 to 8.8. The count is consistent.
2. The Mybizz-Shop schema states 39 tables and holds 39 headings.
3. All eight tables of `spec-accounting-implementation.md` section 2.2 exist in the schema. Every column named in the specification exists in the schema, for all eight tables. The schema holds extra columns (`created_at`, `metadata`, `updated_at` and pre-existing business columns); none conflicts.
4. The specification gives `financial_audit_log` no column table. The schema defines eight columns for it (finding 7).

## 5. Check 4: Financial ADR consistency

1. All ten Financial ADRs named in the statutory register exist in `adr-global`.
2. Cash, cheque and bank transfer as offline methods agree in the ADR, the register, the master plan and the accounting specification.
3. The four supported client markets (UK, EU, US, Canada) and the Switzerland exclusion agree in the ADR and the register. The master plan lists `CHF` among exchange-rate currencies (line 86), which is a currency list, not a client country.
4. Stripe Tax Complete as the client's own choice agrees across the ADR, the register, the master plan, the schema and the concept (finding 1).
5. This check covers existence and the four facts above. It is not a clause-by-clause comparison of the ten ADRs.

## 6. Check 5: access matrix

- `access-matrix.yaml` loads as YAML. It lists `CreditNoteListForm`, `CreditNoteViewerForm` and `SettlementEntryForm`, and the four server functions `list_credit_notes`, `get_credit_note`, `issue_credit_note` and `record_settlement`. It holds no second-gateway entry.

## 7. Check 6: `anvil.yaml`

- `mb-3-cs-app1/anvil.yaml` was last committed on 2026-11-17 and has no uncommitted change. The financial implementation did not touch it.

## 8. Check 7: commits and pushes

1. `project-library-global`, the three project libraries, `pdlf` and `mb-3-cs-app1`: nothing uncommitted, nothing unpushed. No `index.lock` file exists in any repository.
2. `data-mybizz-mgt`: two files uncommitted: `devlog-1.md` (restored to its original text) and `handover-financial-implementation-audit.md` (corrected).
3. `mybizz-os-docs`: one untracked file, `os-reference-docs\mybizz-git-google-drive-sync-explainer.md`. It is not part of the financial work.

## 9. Findings

1. **Stripe Tax Complete. Resolved 2026-12-09.** David ruled: Stripe Payments and Stripe Tax Basic are compulsory; Stripe Tax Complete is voluntary. The live files state it as the client's own choice, which agrees. The new `project-library-global/docs-platform/stripe-operations.md` states the three products and was checked against Stripe's pages.
2. **A PDLF output was edited. Resolved 2026-12-09.** `pdlf-outputs\c20\mb-3-cs-c20-app1-design.md` is again a copy of `DESIGN.md`, with its own doc-id; the malformed link and the old currency text are gone.
3. **Changes outside the devlog. Resolved 2026-12-09.** David deleted `desktop\delete-me.txt` and `desktop\delete-me-2.md` on purpose. `business\mybizz-live\obsolete\` is in the `.gitignore` of `data-mybizz-mgt` and no longer tracked. Every Mybizz repository now ignores `archive/`.
4. **Marketing named a second gateway. Resolved 2026-12-09.** `mybizz-brand-profile.md` and the 10 script files now name Stripe only. The second gateways are also removed from the mb-3-cs library (component requirement, ticket 15, schema fields, design documents, PDLF outputs) and the PDLF wip files.
5. **Two currency designs. Resolved 2026-12-09.** One ruling stands: the system currency is the tax currency of the country of operation; the client sells in the system currency, one nominated currency or the customer's regional currency; all offered currencies are Stripe-supported. It is in the currency ADR and every live document. The 2026-11-25 local-currency design is removed from the PDLF handover, the demand map, the PDLF to-do and the notes file.
6. **Pending schema entry.** The second gateway's fields are removed from `anvil.yaml` and the c17 schema output. The remaining 2026-12-08 migration entries are not yet applied; they clear when the `anvil-yaml` skill and David's Resolve step run.
7. **Specification gap. Resolved 2026-12-09.** `spec-accounting-implementation.md` section 2.2 now lists the eight columns of `financial_audit_log`.
8. **Old paths in the devlog.** `devlog-1.md` still names `docs-platform\financial-system`, a folder that no longer exists. The devlog is a record and is left as written.

## 10. Limits of this audit

- Each of the 157 file changes was compared for size, existence and overlap with the devlog's file lists. Each change was not read line by line against its Work Done bullets.
- Stripe's own facts are checked in `stripe-operations.md` (2026-12-09), not in this audit.
- The ten ADRs were not compared clause by clause with the register, the plan and the specification.
