---
title: "spec-forex-vat-handling"
doc-id: "mb-7a6002f9"
updated: "2026-11-30"
---
# MyBizz Master Template: Forex and VAT Specification

## 1. Entities and Definitions

* **MyBizz:** The SaaS platform provider and maintainer of the master template.
* **Client:** A business subscribing to MyBizz and operating an isolated store and ledger inside a Client Instance.
* **Client Instance:** An isolated operational instance derived from the MyBizz master template.
* **Customer:** A buyer purchasing products or services from a Client on a Client Instance.
* **System Currency:** The immutable base currency set once by the Client during onboarding, matching the Client's home tax jurisdiction (`GBP`, `EUR`, `USD`, or `CAD`).
* **Credo:** Simple, secure, robust, fit for purpose.

---

## 2. Core Operating Rules (12-Point Plan)

1. **No Stripe Adaptive Pricing:** MyBizz never uses Stripe Adaptive Pricing or Stripe's checkout-time currency conversion. Stripe must not convert currency values on the fly at checkout.
2. **Client Jurisdictions:** MyBizz Clients operate in any of the following jurisdictions: EU, US, UK, or Canada.
3. **Checkout and Tax Engine:** Stripe is the sole online checkout gateway, and Stripe Tax handles tax calculation and compliance rules per region.
4. **Tax Registration Thresholds:** Regional tax (VAT / Sales Tax / GST / HST / PST) applies only in regions where the Client has reached the statutory registration threshold and holds an active tax registration in Stripe Tax.
5. **Reference Standards:** MyBizz uses **ISO 4217** (three-letter currency codes and minor-unit decimal definitions), **ISO 3166-1 alpha-2** (two-letter country codes), and daily **XE** exchange rate tables for commercial catalog localization.
6. **Base Product Pricing:** Clients enter and store all catalog product prices in their **System Currency, excluding VAT/tax** (`product.system_price`).
7. **Automated Daily FX Table Sync:** A scheduled MyBizz background job updates the Client Instance's commercial forex table from XE once every 24 hours at a fixed UTC time.
8. **Localization & Auto-Update Switch:** The Client dashboard includes a settings switch enabling automatic recalculation of localized storefront catalog prices using the latest daily FX rate.
9. **Catalog Price Recalculation Script:** When the Client's auto-update switch is enabled, the daily FX job executes a script that recalculates all localized storefront prices from `product.system_price`.
10. **Automated Daily VAT Table Sync:** A scheduled MyBizz background job updates the UK and EU country VAT rate tables in the Client Instance from authoritative government/EU sources once every 24 hours at a fixed UTC time.
11. **Region-Based Catalog VAT Display Logic:** For Customers browsing from the UK or EU—where the Client is VAT-registered for that jurisdiction—MyBizz adds the applicable regional VAT rate to the displayed catalog price. For Customers in the US, Canada, or regions where the Client is not VAT-registered, catalog prices display excluding tax.
12. **Stripe Checkout Charge & Tax Extraction:** At checkout, Stripe charges the Customer the exact localized price provided by MyBizz:
    * **USA and Canada (`tax_behavior: 'exclusive'`):** Stripe Tax adds applicable state/provincial tax on top of the provided base price where the Client has reached the tax threshold and registered.
    * **UK and EU (`tax_behavior: 'inclusive'`):** Stripe does not add VAT on top of the provided catalog price because VAT was already included in the storefront price. Stripe Tax calculates the VAT proportion retrospectively from the inclusive total.

---

## 3. Technical & Accounting Safeguards

### 3.1 Storefront Display FX vs. Statutory Tax Accounting FX
* **Storefront Catalog Localization (Commercial):** Uses the daily **XE** feed (ISO 4217) to compute localized Customer-facing prices when `auto_update_prices` is enabled. Because MyBizz passes the exact localized `unit_amount` and `currency` directly into Stripe Checkout (`price_data`), the Customer pays the exact price displayed on the catalog with zero conversion drift.
* **Statutory Invoice & Tax Reporting (Ledger):** When an order completes and MyBizz writes the `invoice` record in the Client's System Currency (`invoice.system_amount` and `invoice.tax_amount_system`), MyBizz locks the conversion rate on the invoice date using the Client's mandatory statutory tax source:
  * **GBP Client Instances:** **HMRC Monthly Exchange Rate** (published on GOV.UK).
  * **All Other Client Instances (`EUR`, `USD`, `CAD`):** **European Central Bank (ECB) Daily Reference Rate** (latest published rate in force at invoice creation timestamp).

### 3.2 Cash Settlement & Realized FX Gain/Loss
* **Stripe Settlement:** Every online payment is recorded in the `payments` table at the exact System Currency amount settled into the Client's Stripe balance (`BalanceTransaction.amount`), never at an estimated rate.
* **Offline Bank Transfers:** For manual bank wires or checks, the Client enters the foreign amount paid, the exact System Currency amount credited on the bank statement, the settlement date, and any bank fee.
* **Realized FX Gain/Loss:** Calculated automatically upon settlement as:
  `Realized FX Gain/Loss = Settled System Amount - Proportional Invoice System Amount`
* **Refunds and Chargebacks:** Recorded at the exact System Currency amount deducted by Stripe on the refund/dispute settlement date (`BalanceTransaction`), with any rate variance booked to realized FX gain/loss.

### 3.3 Catalog VAT Logic & Threshold Synchronization
* Each Client Instance maintains a regional registration flag (`is_vat_registered_in_region`) synchronized with the Client's active registrations in Stripe Tax.
* **UK & EU Customers:**
  * If `is_vat_registered_in_region == true`: Catalog price = `round_iso4217(local_net_price * (1 + country_vat_rate))`; Stripe Checkout receives `tax_behavior: 'inclusive'`.
  * If `is_vat_registered_in_region == false`: Catalog price = `local_net_price` (`0%` VAT added); Stripe Checkout receives `tax_behavior: 'inclusive'` with `0%` tax calculated by Stripe Tax.
* **US & Canada Customers:**
  * Catalog price = `local_net_price` (always tax-exclusive on storefront); Stripe Checkout receives `tax_behavior: 'exclusive'` and adds applicable tax only where the Client holds an active registration in Stripe Tax.

### 3.4 ISO 4217 Minor-Unit Precision
* All database monetary columns use exact fixed-point decimals (`DECIMAL(19,4)`), and exchange rates use `DECIMAL(18,8)`.
* When constructing Stripe Checkout `unit_amount` integers, amounts are converted to minor units according to ISO 4217 (e.g., `2` decimal places for `GBP`, `USD`, `EUR`, `CAD`; `0` decimal places for `JPY`; and Stripe's explicit two-decimal API rule for `ISK`).

---

## 4. End-to-End Execution Pipeline

1. **Daily FX Cron Job:**
   * Fetch latest ISO 4217 rates from XE -> update `fx_rates` table.
   * For every Client Instance where `auto_update_prices == true`, recalculate `product_localized_prices` from `product.system_price`.
2. **Daily VAT Cron Job:**
   * Fetch latest UK and EU VAT rates -> update `country_vat_rates` table (keyed by ISO 3166-1 alpha-2 country code and tax category).
3. **Storefront Session Resolution:**
   * Detect Customer country (ISO 3166-1 alpha-2) via geolocation or manual selector.
   * If `client.localization_enabled == false`, serve `client.system_currency`.
   * If `client.localization_enabled == true`, resolve regional currency (ISO 4217) and apply Section 3.3 VAT rules.
4. **Stripe Checkout Creation:**
   * Pass `currency`, `unit_amount`, `tax_code`, and `tax_behavior` (`inclusive` for UK/EU; `exclusive` for US/CA) with `automatic_tax: { enabled: true }`.
   * Lock Customer country at checkout to match the country used during catalog rendering.
5. **Post-Payment Webhook Ingestion (`payment_intent.succeeded` / `charge.succeeded`):**
   * Issue `invoice` locked to the Client's statutory rate (`HMRC` for `GBP`; `ECB` for all others).
   * Fetch Stripe `BalanceTransaction` -> record exact settled System Currency amount on `payments` -> compute and store `realized_fx_gain_loss`.
