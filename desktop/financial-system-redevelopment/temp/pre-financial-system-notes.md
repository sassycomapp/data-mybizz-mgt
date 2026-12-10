---
title: "pre-financial-system-notes"
updated: "2026-12-10"
doc-id: "mb-bd1e9f61"
---

# Pre-financial-system notes

Financial system material cut from the desktop task lists.

## From system-adjustments-task-list.md

## 2. Currency (all Mybizz apps)

***[SEE: "C:\data-mybizz-mgt\desktop\financial-system-redevelopment"
This financial system is a newly designed system and only partially implemented if at all. It covers: 2. Currency (all Mybizz apps) - This section of this document]***

- **System currency:** the tax currency of the country in which the client operates. The client nominates that country at onboarding; its tax currency becomes the system currency, fixed once confirmed. It is the currency of the books, reports and tax returns.
- **Prices:** the client prices every product and service in the system currency.
- **Storefront currency:** in the Storefront Currency settings of the dashboard (role-based access control: Owner and Manager), the client selects one of three settings: sell only in the system currency; sell in one nominated currency; or sell in the currency of the customer's region. Every currency offered is a currency that Stripe supports.
- **Charging:** the customer is charged in the displayed currency; Stripe converts to the system currency at capture.
- **Books (one method, always):** every sale, invoice and payment stores the transaction amount in the customer's currency (`currency`) and the system-currency amount (`system_amount`), with the rate used in `exchange_rate`. Books, reports, the dashboard and contact totals use `system_amount`. The later difference between that amount and what reaches the bank is a realised exchange gain or loss for the client's accountant.
- **Payouts:** where the money lands does not affect the records.
- **Refunds:** paid in the currency the customer paid in.
- The term is "display currency".
- Mybizz is not a merchant of record and not a payment gateway.


## 4. Mybizz Enterprise (common to Mybizz CS and Mybizz Shop)

- A plan any Mybizz CS or Mybizz Shop client may move up to, at the client's discretion. Mybizz FDA does not offer it. It replaces the standard plan; it is not an add-on.
- Price: £299 a month; £2,990 a year (ten months, the standard annual rule); the move to Enterprise charged at one month's price, once (the assisted-setup rule). Prices in the other market currencies follow the same proportion as the standard plan.
- Hosting: a Hetzner `CCX33` server of the client's own (8 dedicated vCPU, 32 GB memory), with backups; an 8 GiB container (fixed size, outside the 2 GiB automatic limit of App 5); database connections sized to the client; a private test copy (catalogue and settings, no customer data) in a second container on the same server; the same release image and release day as every client. Database stays in Mybizz's Ubicloud service.
- Cost to Mybizz: about £139 a month (€166.69 / £139.02 in `spec-client-instance-hosting.md`), leaving about £160 a month margin (a standard client leaves about £113).
- Purpose: a client that is large all year. A short spike is met by App 5 raising a container to 2 GiB. No custom features, ever.


## 5. Referral credit

- Recorded in `adr-global/adr-tiers-model.md` ("Referral credit") and `specifications-global/spec-client-billing.md` section 4.1; App 5 keeps the `referrals` table and each client's `referral_code` and `referred_by`; the client instance shows them in `plan_summary`; tests BR-10 and RL-23.
- Only the standard annual plan takes part. An annual client earns one credit per referred client whose first annual payment completes; each credit takes one month's price off the referring client's next annual renewal, at most 5 per renewal. With the annual plan's two free months, the most a client can save is 7 months of 12 (58.3%).
- Mybizz Enterprise takes no part.
- Mybizz FDA has no annual plan (£45 a month, `mb-1-fda-concept.md` line 226–227) and takes no part, because the margin on a Mybizz FDA client is too small.


## A. Currency

1. The currency rule (section above) is recorded in `project-library-global` (the currency ADR, `pol-common-aspects-for-mybizz-anvil-applications`, `spec-integration`, `spec-nomenclature`, `spec-onboarding-implementation-plan`, `test-suite/ts-catalogue.md`), in the mb-3-cs, mb-1-fda and mb-4-ecom project libraries, and in the mb-3-cs screen requirements and access matrix.

8. Apply every outstanding mb-3-cs schema change to `mb-3-cs-app1/anvil.yaml` through the `anvil-yaml` skill: the 2026-12-08 financial-realignment migration and item 6. The C17 schema copy is regenerated from the result.

## D. Mybizz Enterprise (common to Mybizz CS and Mybizz Shop)

13. `specifications-global/spec-client-instance-hosting.md`: a section on the dedicated server (Part 1, section 4) — how App 5 sets it up, sizes it, releases to it, backs it up, rebuilds it, and runs the private test copy.
14. `adr-global/adr-automatic-resizing.md`: an Enterprise container has a fixed 8 GiB, outside the 2 GiB automatic limit.
15. `adr-global/adr-tiers-model.md`: Mybizz Enterprise as a plan (Part 1, section 4). Then `adr-fair-use-limits.md`, `adr-mybizz-management-visibility.md` and `spec-observability.md` refer to the plan.
16. `mb-4-ecom-concept.md` and `mb-4-ecom-architecture-report.md`: refer to the common plan instead of describing it.


## E. Referral credit

17. `adr-global/adr-tiers-model.md` and `specifications-global/spec-client-billing.md` section 4.1: the referral credit applies only to the standard annual plan; Mybizz Enterprise takes no part in it.
18. New ADR in `mb-1-fda-project-library/adr-local/`: Mybizz FDA has no annual plan and takes no part in the referral credit, because the margin on a Mybizz FDA client is too small; Mybizz FDA is a tool, a subset of the Mybizz CS and Mybizz Shop platforms.


## From system-adjustments-task-list.md (section 6 and item 6)

- Currency verified state: the rule is carried by every live document. `mb-3-cs-app1/anvil.yaml` and `pdlf-outputs/c17/mb-3-cs-c17-app1-anvil-db-schema.yaml` change only through the 2026-12-08 migration, which is not yet applied.
- Item 6 (currency part): mb-3-cs `authoritative-schema.md` and `schema-migration-log.md`: add `exchange_rate` to `payments`, `invoice` and `orders`.
- The `project-template` repository holds no currency or policy material.

## From current-critical-tasks-and-system-setup.md

   3. **Finance system implementation and realignment** — from start to finish *(100% critical implementation task with top urgency)*

### Financial System Directory

**Base Path:** `C:\data-mybizz-mgt\desktop\financial-system-redevelopment`

* `C:\data-mybizz-mgt\desktop\financial-system-redevelopment\temp\README.md`
* `C:\data-mybizz-mgt\desktop\financial-system-redevelopment\permanent files\statutory-justification-register.md` *(Essential reference file)*
* `C:\data-mybizz-mgt\desktop\financial-system-redevelopment\Working Folder\how-adr's-were-renamed.md` *(Cursory reference file)*
* `C:\data-mybizz-mgt\desktop\financial-system-redevelopment\source files\financial-management-system-and-implementation-plan.md`
* `C:\data-mybizz-mgt\desktop\financial-system-redevelopment\source files\impact-analysis-and-re-alignment-plan-pdlf-system-and-mb-3-cs-app-1-post-step 22.md`
