---
title: "stripe-operations"
doc-id: "mb-c82eca43"
updated: "2026-12-10"
---
# Stripe Payments & Stripe Tax Overview

## Stripe Payments
Core payment processing infrastructure for accepting online and in-person payments globally.
* Supports credit/debit cards, digital wallets, bank debits, and local payment methods across 135+ currencies.
* Handles checkout flows, authorization, fraud prevention, and merchant payouts.
* **Standard pricing (US baseline):** 2.9% + $0.30 per successful domestic card transaction (international/currency conversion fees extra).

## Stripe Tax (Tax Basic)

### What it does
* Monitors tax thresholds/obligations and sends alerts.
* Automatically calculates and collects sales tax, VAT, and GST across 100+ countries.
* Validates customer tax IDs and handles reverse charges/exemptions.
* Generates exportable tax reports (you handle registrations and filings yourself).

### What it costs
* **Pay-as-you-go:** Only charged in jurisdictions where you are registered to collect tax.
* **No-code integrations:** 0.5% per transaction (Checkout, Billing, Invoicing, Payment Links).
* **API:** $0.50 per transaction (includes 10 calculation API calls; $0.05 per extra call).

## Stripe Tax Complete

### What it does
* Includes everything in Stripe Tax Basic (monitoring, calculation, collection, reporting).
* Automates tax registrations with tax authorities.
* Automates tax return filings and remittances (via Stripe/TaxJar in the US, and partners like Taxually globally).

### What it costs
Subscription-based on a 1-year contract (billed monthly) across four tiers:
* **Tier 1:** $90/month (200 transactions/mo, 2 registrations/yr, 4 filings/yr)
* **Tier 2:** $430/month (1,000 transactions/mo, 4 registrations/yr, 12 filings/yr)
* **Tier 3:** $1,000/month (2,500 transactions/mo, 6 registrations/yr, 20 filings/yr)
* **Tier 4:** $1,500/month (5,000 transactions/mo, 10 registrations/yr, 32 filings/yr)

---

## Availability & Coverage (US, UK, CA, EU Operators)

> **Question:** Are all 3 available to business operators in US, UK, CA, EU? Operators in these 4 zones sell to all destinations where Stripe Payments takes payments.

**Yes, with important destination-based limits:**

### Operator (Merchant) Availability — YES for all 4 zones
Business operators registered in the US, UK, Canada, and EU all have full access to Stripe Payments, Stripe Tax (Basic), and Stripe Tax Complete.

### Customer Destination Coverage — NO (Stripe Payments reaches more destinations than Stripe Tax)
* **Stripe Payments:** Accepts payments from buyers in 195+ countries (virtually worldwide, excluding sanctioned regions).
* **Stripe Tax (Calculation & Collection):** Only supports tax calculation/collection in 100+ countries (and in many non-US/EU/UK/CA markets, this is restricted to digital products only). For the remaining ~90+ countries where Stripe Payments accepts money, Stripe Tax does not calculate or collect local taxes.
* **Stripe Tax Complete (Registrations & Filings):** Supports automated registrations and filings in 90+ countries (via Stripe directly in the US, Canada, and EU non-Union OSS, and via partners like TaxJar/Taxually elsewhere). Non-US registrations and filings also carry extra per-registration/per-filing surcharges on top of the monthly plan.

---

## Destination Coverage Matrix

| Buyer Location | What You Sell | Stripe Payments | Stripe Tax / Tax Complete |
| :--- | :--- | :--- | :--- |
| **~40+ Major Markets** (US, UK, CA, EU, AU, JP, etc.) | Physical or Digital | Processes payment | Calculates & files tax for both physical and digital goods. |
| **~60+ Other Markets** (India, Mexico, S. Korea, Kenya, etc.) | Digital products | Processes payment | Calculates & files local digital VAT/GST. |
| **~60+ Other Markets** (same as above) | Physical goods | Processes payment | Does not calculate tax (customs/carrier handles import tax at the border). |
| **Remaining ~90+ Countries** | Physical or Digital | Processes payment | Does not calculate tax (generally no foreign-seller tax laws exist there). |
