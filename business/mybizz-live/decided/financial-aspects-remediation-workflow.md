---
title: "financial-aspects-remediation-workflow"
doc-id: "mb-5cefbf40"
updated: "2026-11-30"
---




## Prompt to Claude:

We are currently in limbo between PDLF steps 22 and 23. We have stopped to adress a few issues. One of thos issues is the re-assessment of the financial aspects of Mybizz. In a previous session you assembled the attached report. Our task now is to remediate/ rebuild the concept plan, design and planning of the financial aspects systems. We will then need to realign the build plans accordingly. The critical objective is to ensure the design and build integrity of the mybizz financial aspects.

assume the role of chief software engineer for the Mybizz project and plan a sequencial workflow, itemizing each task and indicating the rationale/ justification at each step which will culminate in the complete implementation of these financial aspects objectives

**Next action:** answer questions 1 and 2 at the bottom. Phases 1 to 7 cannot start until those two decisions are made.

### Plan: rebuilding the Mybizz money system

**The approach**

1. Write the money rules once, in one global specification. Every app and document then takes its rules from that specification and never sets its own.
2. Correct the documents in dependency order: specification, then the shared tables, then mb-3-cs, then mb-4-ecom, then the tickets and PDLF.
3. Build and test only after every document agrees with every other.

#### Phase 0: Freeze and decide (about 1 session)

| #   | Who                          | Task                                                                                                               | Why                                                                                   |
| --- | ---------------------------- | ------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------- |
| 0.1 | Claude, with your permission | Set the 10 money tickets (15, 21–24, 26, 27, 38, 39, 45) to `on-hold`.                                             | No agent can build the faulty design while the rest of this plan is under way (F-01). |
| 0.2 | Claude                       | Clone the repositories again (read-only) and check every finding against the current files.                        | The report comes from an earlier session. The files may have changed since then.      |
| 0.3 | You                          | Answer questions 1–6 below.                                                                                        | These are decisions about your intent. Every specification below depends on them.     |
| 0.4 | You                          | Ask Paddle how VAT applies to Paddle's payouts to Mybizz-Live (F-31). Record the answer in `developers-duties.md`. | Only Paddle can confirm this.                                                         |

#### Phase 1: One money specification (2–3 sessions)

| #   | Who    | Task                                                                                                                                                                                                                                                                         | Why                                                                                                  |
| --- | ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| 1.1 | Claude | Finish `spec-accounting-implementation.md` in project-library-global. It covers the tax service, exchange rates, rounding, when invoices are issued, credit notes, Stripe Checkout, webhook events, payouts, reconciliation, export mappings, report bases and access rules. | All 31 findings come down to rules written differently in different places. One source removes that. |
| 1.2 | Claude | Bring the global ADRs and specifications into line with the money specification. The ADRs are the PDF invoice, system currency and webhook ones. The specifications are integration, API, payment security, Vault, platform standards §6 and client billing.                 | These are the documents agents copy code from (F-11, F-13, F-15, F-17, F-18, F-19, F-27).            |
| 1.3 | You    | Read the specification and approve it. Optional: have a UK accountant review the VAT sections.                                                                                                                                                                               | Errors in tax rules carry legal risk. A professional check is normal practice.                       |

#### Phase 2: Shared tables in the project template (1 session)

| #   | Who    | Task                                                                                                                                                                                                             | Why                                                                                                      |
| --- | ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| 2.1 | Claude | Define the money tables every app shares. Invoices, invoice lines, credit notes, payments, payouts, exchange rates, the webhook log and a structured audit log. None of these tables links to an app-only table. | mb-4-ecom starts from the template, so both apps get the same money core (F-03, F-07, F-14, F-20, F-29). |

#### Phase 3: Correct mb-3-cs (2–3 sessions)

| #   | Who                          | Task                                                                                                                                                                                                                                 | Why                                                                                                                                                       |
| --- | ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 3.1 | Claude                       | Update `authoritative-schema.md` to match the specification and the template.                                                                                                                                                        | This is the source for the single migration (F-02 and the schema items in the findings).                                                                  |
| 3.2 | Claude                       | Rewrite the flows to one rule: invoice when paid, a balance invoice on completion, and a refund plus credit note on cancellation. The files are the architecture reference, DESIGN.md, user-flows, SRS and integration-architecture. | This fixes the double invoices, the overdue reminders sent to customers who already paid, and cancellations that refund nothing (F-04, F-05, F-21, F-22). |
| 3.3 | Claude                       | Rewrite the money screen requirements, the glossary and `access-matrix.yaml`.                                                                                                                                                        | Step C22/C23 must review the corrected screens, not the old ones (F-16, F-28).                                                                            |
| 3.4 | Claude, with your permission | Remove PayPal and Paystack. Delete `metrics.py`.                                                                                                                                                                                     | Stripe is the only payment provider (F-26, F-30).                                                                                                         |
| 3.5 | Claude                       | Add money tests to `ts-catalogue.md`: advance payment, deposit plus balance, foreign currency, partial refund, chargeback, payout match and export.                                                                                  | Each finding needs a test that proves it is fixed.                                                                                                        |

#### Phase 4: Correct mb-4-ecom (1 session)

| #   | Who    | Task                                                                                                                                                               | Why                                                        |
| --- | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------- |
| 4.1 | Claude | Update the commerce schema and lifecycles. Rename the shop `orders` table. Put tax on each invoice line. Add gift-card voucher types. Remove `prices_include_tax`. | The shop then uses the same money core (F-09, F-24, F-25). |

#### Phase 5: Independent check (1 session)

| #   | Who                          | Task                                                                                                                        | Why                                                        |
| --- | ---------------------------- | --------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| 5.1 | Claude                       | Search every repository for retired terms, such as PayPal, `business_profile.tax_rate`, "the client's rate" and `invoices`. | Confirms that no old rule is left anywhere.                |
| 5.2 | Claude, with your permission | Have a separate agent that has not seen the work check all 31 findings against the files.                                   | Money is high-stakes, so the work should not grade itself. |

#### Phase 6: Realign the build plans (1–2 sessions)

| #   | Who                            | Task                                                                                                                                                | Why                                                                                                                                    |
| --- | ------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| 6.1 | Claude                         | Rewrite the 10 tickets. Add new tickets for the tax service, exchange rates, credit notes, payouts, reconciliation and export, in dependency order. | Agents build straight from the tickets (F-01).                                                                                         |
| 6.2 | Claude writes it, you apply it | Write one combined schema migration and apply it through the Step 17 process (OpenCode writes it, you apply it with Resolve).                       | One migration avoids applying the 2026-11-24 currency migration and then reversing it (F-02).                                          |
| 6.3 | Claude                         | Add a gate to PDLF: domain specifications such as money and legal must be complete before design starts.                                            | The root cause was that mb-3-cs entered PDLF before the accounting research was finished. The gate stops this happening on other apps. |
| 6.4 | You                            | Resume PDLF at C22/C23.                                                                                                                             | The screen review then works from corrected requirements.                                                                              |

#### Phase 7: Build and prove through PDLF (built in normal PDLF runs)

| #   | Who         | Task                                                                                                                                                                                  | Why                                                                  |
| --- | ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| 7.1 | PDLF agents | Build in this order: tax service, exchange rates, invoices and credit notes, Stripe Checkout and webhooks, refunds, payouts and reconciliation, reports and export, access and audit. | Each part depends on the parts before it.                            |
| 7.2 | You         | Run every 3.5 scenario in Stripe test mode. Import an export file into a Xero or QuickBooks trial account.                                                                            | Proves the money flows end to end before any client uses the system. |

### Questions

1. **D-1, who calculates tax.** Your memory notes record two decisions from 26 Nov. One says Stripe Tax is always on for every client. The other says Mybizz VAT tables handle the UK and EU, and Stripe Tax handles the US and Canada. Which do you want?
   - Recommended: Stripe Tax for every sale, with prices set to include VAT for UK and EU consumers.
   - Justification: UK and EU customers still see one VAT-inclusive price on the product page and at checkout. Stripe keeps the rates and the place-of-tax rules up to date. Mybizz does not have to maintain those rules or carry the liability for them.
2. **D-2, book-keeping exchange rate.** Confirm these sources: HMRC for GBP, ECB for EUR, Bank of Canada for CAD, and the ECB rate (through Frankfurter) for USD.
   - Recommended: yes. Each rate is fixed when the invoice is issued, and the actual gain or loss is recorded when payment arrives.
3. **Spec documents.** Should `spec-forex-vat-handling.md` be merged into `spec-accounting-implementation.md`?
   - Recommended: merge them, so the rules sit in one place.
4. **Cancellations.** Should each service carry its own cancellation policy?
   - Recommended: yes. The default is that a no-show keeps the deposit.
5. **Currency settings tab.** Owner only, or Owner and Manager?
   - Recommended: Owner only, with a fresh second-factor check before changes.
6. **E-invoices.** Should Mybizz generate the structured e-invoice file (EN 16931) for every invoice to a business customer now?
   - Recommended: yes. Sending through the Peppol network becomes an optional integration a client can switch on.
