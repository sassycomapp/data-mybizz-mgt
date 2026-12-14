---
title: "master-task-list"
doc-id: "mb-3052265b"
updated: "2026-12-14"
---
# Master Task List — mybizz-OS

Open tasks for mybizz-OS-level work, in preferred execution order.
PDLF-specific work lives on [[[pdlf:pdlf-library/docs-local/pdlf-todo|Active PDLF To-Do List]]](C:/pdlf/pdlf-library/docs-local/pdlf-todo.md);
deferred matters on Deferred and Unresolved Matters. Completed items
are reviewed below the line, then migrated to canonical docs and removed.

---

# Task list


## mb-3-cs

1. Re-run mb-3-cs from PDLF Step 12, so the design takes the shared selling module and the Stripe design. The selling module (catalogue, stock, orders including counter sales, collection, downloads) is now part of Mybizz-CS ([[[default:adr-global/adr-shared-selling-module]]](C:/dev/project-library-global/adr-global/adr-shared-selling-module.md)), and Stripe follows [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md), [[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md) and [[[default:specifications-global/spec-stripe-payments-and-tax]]](C:/dev/project-library-global/specifications-global/spec-stripe-payments-and-tax.md). The Step 12 to 22 outputs predate both. David reopens `concept-locked` and `domain-locked`, and the orchestrator sets Steps 12 to 22 back to pending, by the re-run procedure of [[[pdlf:app-factory/phase-a-init/a01-reference|Step 1 Reference]]](C:/pdlf/app-factory/phase-a-init/a01-reference.md), section 6. Step 11 stands. `pdlf-todo.md` A6 follows the re-run of Step 22, then Step 23.

2. Amend the Clause Builder. The Clause Builder is an existing feature, designed and under development; this amends and extends it, with the approved design (2026-11-25) below. Work it in mb-3-cs, mb-4-ecom and project-library-global together; the schema changes join the next `anvil.yaml` update (`pdlf-todo.md` A6, item 1).
   - **Design:**
     - Three tables: `policies` (one row per policy: name, version, published date, page address, active), `policy_clauses` (one row per clause of the client's policies: policy link, category, title, clause text, sort order, active, `feature_key` for cookie clauses tied to maps, video or payments), `clause_library` (Mybizz's suggested clauses, read-only to the client, updated by Mybizz releases).
     - Every policy is shown in one display form (`PolicyPage`), one policy at a time.
     - The client creates a policy by naming it, then picks suggested clauses (each pick is copied into the client's policy) or writes clauses of their own. Every clause in a client's policy can be edited, switched off, reordered or deleted.
     - Mybizz suggests; the client decides. Policies are optional.
     - Onboarding requires only the switch by which the client acknowledges responsibility for the business's policies. No policy has to be published before go-live. The footer and consent links show only published policies.
     - Publishing raises the policy's version, keeps a copy at `legal/{policy}/v{version}.html` in R2, and consent records (kept 7 years) point to the version.
     - `privacy_policy`, `t_and_c` and `cookie_policy` (Mybizz-CS) and `returns_policy` and `delivery_policy` (Mybizz-Ecom) are replaced by these three tables. Mybizz-Ecom's returns and delivery policies are seeded suggestions.
   - **Changes (numbers from the former system adjustments list):**
     6. `project-library-global/docs-platform/authoritative-schema.md` section 8.6 to 8.8 and mb-3-cs `schema-migration-log.md`: replace `privacy_policy`, `t_and_c` and `cookie_policy` with `policies`, `policy_clauses` and `clause_library`.
     7. `authoritative-schema.md` sections 26.1 and 26.2 (Mybizz-Ecom) and `mb-4-ecom-schema-scope.md`: the same three policy tables, also replacing `returns_policy` and `delivery_policy`.
     8. Apply every outstanding mb-3-cs schema change to `mb-3-cs-app1/anvil.yaml` through the `anvil-yaml` skill: the 2026-12-08 financial-realignment migration and item 6. The C17 schema copy is regenerated from the result.
     9. `specifications-global/spec-legal-documents-and-consent.md` and `adr-global/adr-legal-policy-responsibility-acknowledgement-and-clause-builder-architecture.md`: the design above.
     10. Remove the rule that policies must be published before go-live; onboarding asks only for the responsibility acknowledgement switch. Files: the legal spec, `pol-common-aspects-for-mybizz-anvil-applications.md`, `test-suite/ts-conformance-checks.md`, ticket 40, `GLOSSARY.md`, both design docs and the locked copies B12, B14, B15, B16.
     11. Screen requirements: `ClauseBuilder`, `PolicyEditorForm`; `PrivacyPolicyPage`, `TermsConditionsPage` and `CookiePolicyPage` become one `PolicyPage`; `FooterComponent` shows only published policies.
     12. Align with the new tables: `custom-component-requirements-matrix.md`, `DESIGN.md`, the SRS, ticket 12, `mb-3-cs-architecture-reference.md`, `adr-local/adr-schema-scope-reduction.md`, the locked copies C17 and C20.
3. Move business and marketing content out of the three concept documents (`mb-3-cs-concept.md`, `mb-1-fda-concept.md`, `mb-4-ecom-concept.md`) to `C:\data-mybizz-mgt\business` or `C:\data-mybizz-mgt\marketing`. Candidates: Mybizz-CS sections 3 (founder story), 6 (competitive positioning), 9 (pricing strategy) and 12 (key messages); Mybizz-Ecom section 8 (market position). The concepts are inputs to locked PDLF gates, so do this with item 1 (the re-run from Step 12).

## project-library-global

1. Mybizz Enterprise: `specifications-global/spec-client-instance-hosting.md` gains a section on the dedicated server: how App 5 sets it up, sizes it, releases to it, backs it up, rebuilds it, and runs the private test copy. App 5's behaviour is designed in the `mb-5-mgmt` run (entry 08), so the section is written there. The plan, its price, its hosting facts and its exclusion from the referral credit are already in `adr-global/adr-tiers-model.md`, `spec-client-billing.md`, `spec-client-instance-hosting.md` section 11, `adr-automatic-resizing.md`, `adr-fair-use-limits.md`, `adr-mybizz-management-visibility.md` and `spec-observability.md`.
