---
title: "master-task-list"
doc-id: "mb-3052265b"
updated: "2026-12-10"
---
# Master Task List — mybizz-OS

Open tasks for mybizz-OS-level work, in preferred execution order.
PDLF-specific work lives on [[[pdlf:pdlf-library/docs-local/pdlf-todo|Active PDLF To-Do List]]](C:/pdlf/pdlf-library/docs-local/pdlf-todo.md);
deferred matters on Deferred and Unresolved Matters. Completed items
are reviewed below the line, then migrated to canonical docs and removed.

---

# Task list


## mb-3-cs

1. Re-open Mybizz CS design steps b12 to b16 for the shared selling module and the Stripe design. The selling module (catalogue, stock, orders including counter sales, collection, downloads) is now part of Mybizz CS ([[[default:adr-global/adr-shared-selling-module]]](C:/dev/project-library-global/adr-global/adr-shared-selling-module.md)), and Stripe follows [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md), [[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md) and [[[default:specifications-global/spec-stripe-payments-and-tax]]](C:/dev/project-library-global/specifications-global/spec-stripe-payments-and-tax.md). The b12 to b16 PDLF outputs predate both.

2. Amend the Clause Builder. The Clause Builder is an existing feature, designed and under development; this amends and extends it, with the approved design (2026-11-25) below. Work it in mb-3-cs, mb-4-ecom and project-library-global together; the schema changes join the next `anvil.yaml` update (`pdlf-todo.md` A6, item 1).
   - **Design:**
     - Three tables: `policies` (one row per policy: name, version, published date, page address, active), `policy_clauses` (one row per clause of the client's policies: policy link, category, title, clause text, sort order, active, `feature_key` for cookie clauses tied to maps, video or payments), `clause_library` (Mybizz's suggested clauses, read-only to the client, updated by Mybizz releases).
     - Every policy is shown in one display form (`PolicyPage`), one policy at a time.
     - The client creates a policy by naming it, then picks suggested clauses (each pick is copied into the client's policy) or writes clauses of their own. Every clause in a client's policy can be edited, switched off, reordered or deleted.
     - Mybizz suggests; the client decides. Policies are optional.
     - Onboarding requires only the switch by which the client acknowledges responsibility for the business's policies. No policy has to be published before go-live. The footer and consent links show only published policies.
     - Publishing raises the policy's version, keeps a copy at `legal/{policy}/v{version}.html` in R2, and consent records (kept 7 years) point to the version.
     - `privacy_policy`, `t_and_c` and `cookie_policy` (Mybizz CS) and `returns_policy` and `delivery_policy` (Mybizz Shop) are replaced by these three tables. Mybizz Shop's returns and delivery policies are seeded suggestions.
   - **Changes (numbers from the former system adjustments list):**
     6. `project-library-global/docs-platform/authoritative-schema.md` section 8.6 to 8.8 and mb-3-cs `schema-migration-log.md`: replace `privacy_policy`, `t_and_c` and `cookie_policy` with `policies`, `policy_clauses` and `clause_library`.
     7. `authoritative-schema.md` sections 26.1 and 26.2 (Mybizz Shop) and `mb-4-ecom-schema-scope.md`: the same three policy tables, also replacing `returns_policy` and `delivery_policy`.
     8. Apply every outstanding mb-3-cs schema change to `mb-3-cs-app1/anvil.yaml` through the `anvil-yaml` skill: the 2026-12-08 financial-realignment migration and item 6. The C17 schema copy is regenerated from the result.
     9. `specifications-global/spec-legal-documents-and-consent.md` and `adr-global/adr-legal-policy-responsibility-acknowledgement-and-clause-builder-architecture.md`: the design above.
     10. Remove the rule that policies must be published before go-live; onboarding asks only for the responsibility acknowledgement switch. Files: the legal spec, `pol-common-aspects-for-mybizz-anvil-applications.md`, `test-suite/ts-conformance-checks.md`, ticket 40, `GLOSSARY.md`, both design docs and the locked copies B12, B14, B15, B16.
     11. Screen requirements: `ClauseBuilder`, `PolicyEditorForm`; `PrivacyPolicyPage`, `TermsConditionsPage` and `CookiePolicyPage` become one `PolicyPage`; `FooterComponent` shows only published policies.
     12. Align with the new tables: `custom-component-requirements-matrix.md`, `DESIGN.md`, the SRS, ticket 12, `mb-3-cs-architecture-reference.md`, `adr-local/adr-schema-scope-reduction.md`, the locked copies C17 and C20.
3. Move business and marketing content out of the three concept documents (`mb-3-cs-concept.md`, `mb-1-fda-concept.md`, `mb-4-ecom-concept.md`) to `C:\data-mybizz-mgt\business` or `C:\data-mybizz-mgt\marketing`. Candidates: Mybizz CS sections 3 (founder story), 6 (competitive positioning), 9 (pricing strategy) and 12 (key messages); Mybizz Shop section 8 (market position). The concepts are inputs to locked PDLF gates, so do this with item 1 (b12 to b16 re-opening).

## project-library-global

1. Write the missing ADR `adr-common-and-trade-modules`. Nine Mybizz CS documents cite it (among them `design/app1/design-doc.md` and `adr-local/adr-common-feature-reads-trade-data.md`), but the ADR exists nowhere. Its rule, as the Mybizz CS design doc records it: the trade part may use the common part; the common part never uses the trade part; no common table links to a trade table.
2. Add Mybizz Enterprise as a plan, with the referral credit limited to the standard annual plan. Approved 2026-11-25.
   - **Mybizz Enterprise:**
     - A plan any Mybizz CS or Mybizz Shop client may move up to, at the client's discretion. Mybizz FDA does not offer it. It replaces the standard plan; it is not an add-on.
     - Price: £299 a month; £2,990 a year (ten months, the standard annual rule); the move to Enterprise charged at one month's price, once (the assisted-setup rule). Prices in the other market currencies follow the same proportion as the standard plan.
     - Hosting: a Hetzner `CCX33` server of the client's own (8 dedicated vCPU, 32 GB memory), with backups; an 8 GiB container (fixed size, outside the 2 GiB automatic limit of App 5); database connections sized to the client; a private test copy (catalogue and settings, no customer data) in a second container on the same server; the same release image and release day as every client. Database stays in Mybizz's Ubicloud service.
     - Cost to Mybizz: about £139 a month (€166.69 / £139.02 in `spec-client-instance-hosting.md`), leaving about £160 a month margin (a standard client leaves about £113).
     - Purpose: a client that is large all year. A short spike is met by App 5 raising a container to 2 GiB. No custom features, ever.
   - **Referral credit:**
     - Recorded in `adr-global/adr-tiers-model.md` ("Referral credit") and `specifications-global/spec-client-billing.md` section 4.1; App 5 keeps the `referrals` table and each client's `referral_code` and `referred_by`; the client instance shows them in `plan_summary`; tests BR-10 and RL-23.
     - Only the standard annual plan takes part. An annual client earns one credit per referred client whose first annual payment completes; each credit takes one month's price off the referring client's next annual renewal, at most 5 per renewal. With the annual plan's two free months, the most a client can save is 7 months of 12 (58.3%).
     - Mybizz Enterprise takes no part.
     - Mybizz FDA has no annual plan (£45 a month, `mb-1-fda-concept.md` line 226–227) and takes no part, because the margin on a Mybizz FDA client is too small.
   - **Changes:**
     13. `specifications-global/spec-client-instance-hosting.md`: a section on the dedicated server (the Mybizz Enterprise facts above) — how App 5 sets it up, sizes it, releases to it, backs it up, rebuilds it, and runs the private test copy.
     14. `adr-global/adr-automatic-resizing.md`: an Enterprise container has a fixed 8 GiB, outside the 2 GiB automatic limit.
     15. `adr-global/adr-tiers-model.md`: Mybizz Enterprise as a plan (the Mybizz Enterprise facts above). Then `adr-fair-use-limits.md`, `adr-mybizz-management-visibility.md` and `spec-observability.md` refer to the plan.
     16. `mb-4-ecom-concept.md` and `mb-4-ecom-architecture-report.md`: refer to the common plan instead of describing it.
     17. `adr-global/adr-tiers-model.md` and `specifications-global/spec-client-billing.md` section 4.1: the referral credit applies only to the standard annual plan; Mybizz Enterprise takes no part in it.
     - (18) Done: `mb-1-fda-project-library/adr-local/adr-no-annual-plan-and-no-referral-credit.md`.
