---
title: "pre-financial-system-notes"
updated: "2026-12-09"
doc-id: "mb-bd1e9f61"
---

# Pre-financial-system notes

Financial system material cut from the desktop task lists.

## From system-adjustments-task-list.md

## 2. Currency (all Mybizz apps)

***[SEE: "C:\data-mybizz-mgt\desktop\financial-system-redevelopment"
This financial system is a newly designed system and only partially implemented if at all. It covers: 2. Currency (all Mybizz apps) - This section of this document]***

- **System currency:** one per client, set at onboarding, fixed once confirmed; the currency of the books, reports and tax returns.
- **Prices:** the client prices every product and service in the system currency.
- **Selling currencies:** in the Local Currencies tab of the dashboard's Settings page, the client links any currency to any set of countries (`local_currencies`: `currency`, `country_codes`, `rate`, `rounding`, `enabled`). Each country sees exactly one currency; a country with no row pays in the system currency. The client may type a price per item per currency (`{item}_local_prices`); where none is typed, the client's own `rate` and `rounding` produce it. This is the Shopify Markets model.
- **Charging:** the site shows the local price, and Stripe or PayPal charges it.
- **Books (one method, always):** every sale, invoice and payment stores the transaction amount in the customer's currency (`currency`) and the system-currency amount (`system_amount`), converted at the European Central Bank's published rate for the day of the transaction; the rate used is stored in `exchange_rate`. Books, reports, the dashboard and contact totals use `system_amount`. This is how Shopify (shop money and presentment money) and accounting software such as Xero (spot rate on the transaction date) record foreign-currency sales. The later difference between that amount and what reaches the bank is a realised exchange gain or loss for the client's accountant.
- **Payouts:** where the money lands does not affect the records. Stripe pays USD charges into a USD bank account without conversion when the client has added one, and converts other currencies to the default currency. PayPal holds a foreign balance by default, or converts automatically if the client sets that in Payment Receiving Preferences.
- **Refunds:** paid in the currency the customer paid in.
- Retired terms: "display currency", "dual currency". The term is "local currency".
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


## A. Currency: books at the day's exchange rate

1. `project-library-global`: rewrite the books rule (Part 1, section 2) in `adr-global/adr-system-currency-selection-and-immutability.md`, `policy-global/pol-common-aspects-for-mybizz-anvil-applications.md` (aspect 11), `specifications-global/spec-integration.md` and `test-suite/ts-catalogue.md`.
2. `mb-3-cs-project-library`: the same rule in `docs-local/GLOSSARY.md`, `mb-3-cs-concept.md`, `mb-3-cs-architecture-reference.md`, `design/app1/design-doc.md`, `design/app1/design-doc-first-concept.md`, `design/app1/test-plan.md`; `docs-standard-local/` BRD, PRD, SRS, `integration-architecture.md`, `scaffold-spec.md`; `legal-local/client-service-agreement.md`; `specifications-local/spec-test-specification.md`; ticket 22; the locked copies B12, B14, B15, B16 and C17.
3. Rewrite six screen requirements to the Local Currencies design: `ui/settings/SettingsForm/CurrencyTab/CurrencyTab-requirement.md` (becomes the Local Currencies tab), `SettingsForm` (line 28 and key `settings.tab.display_currency`), `ServiceEditorForm` (local prices from `service_local_prices`), `ServiceViewerForm`, `ServicesPage`, `ServiceDetailPage` (price in the customer's local currency where the client sells in it, else the system-currency price).
4. `docs-local/design/app1/access-matrix.yaml` line 360: `DisplayCurrency` becomes `LocalCurrencies` (Owner all, Manager all, every other role none).
5. `mb-4-ecom-project-library`: the same rule in `mb-4-ecom-commerce-schema.md` and `mb-4-ecom-commerce-lifecycles.md`.


8. Apply every outstanding mb-3-cs schema change to `mb-3-cs-app1/anvil.yaml` through the `anvil-yaml` skill: the 2026-11-24 currency migration (`local_currencies`, `service_local_prices`, `package_local_prices`, `currency`, `system_amount`, `tax_amount_system`, removal of `services.display_currency`) and item 6. The C17 schema copy is regenerated from the result.

## D. Mybizz Enterprise (common to Mybizz CS and Mybizz Shop)

13. `specifications-global/spec-client-instance-hosting.md`: a section on the dedicated server (Part 1, section 4) — how App 5 sets it up, sizes it, releases to it, backs it up, rebuilds it, and runs the private test copy.
14. `adr-global/adr-automatic-resizing.md`: an Enterprise container has a fixed 8 GiB, outside the 2 GiB automatic limit.
15. `adr-global/adr-tiers-model.md`: Mybizz Enterprise as a plan (Part 1, section 4). Then `adr-fair-use-limits.md`, `adr-mybizz-management-visibility.md` and `spec-observability.md` refer to the plan.
16. `mb-4-ecom-concept.md` and `mb-4-ecom-architecture-report.md`: refer to the common plan instead of describing it.


## E. Referral credit

17. `adr-global/adr-tiers-model.md` and `specifications-global/spec-client-billing.md` section 4.1: the referral credit applies only to the standard annual plan; Mybizz Enterprise takes no part in it.
18. New ADR in `mb-1-fda-project-library/adr-local/`: Mybizz FDA has no annual plan and takes no part in the referral credit, because the margin on a Mybizz FDA client is too small; Mybizz FDA is a tool, a subset of the Mybizz CS and Mybizz Shop platforms.


## From system-adjustments-task-list.md (section 6 and item 6)

- Currency verified state: `mb-3-cs` app1 still carries "display currency": the six `ui/` requirements of item 3; `access-matrix.yaml` line 360 (`DisplayCurrency`); `mb-3-cs-app1/anvil.yaml` line 3335 and `pdlf-outputs/c17/mb-3-cs-c17-app1-anvil-db-schema.yaml` line 3334 (`display_currency`). `GLOSSARY.md` names "display currency" only as a term to avoid, which is correct.
- The 2026-11-24 currency migration is in `docs-local/schema-migration-log.md` and `authoritative-schema.md` (74 tables), not yet in `anvil.yaml`.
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
