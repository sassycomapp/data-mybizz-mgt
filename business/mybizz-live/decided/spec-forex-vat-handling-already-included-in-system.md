---
title: "spec-forex-vat-handling-already-included-in-system"
doc-id: "mb-debc10cd"
updated: "2026-11-30"
---
# MyBizz Master Template: Forex and VAT Specification

## 1. Entities and Definitions

* **MyBizz:** The SaaS platform provider and maintainer of the master template.
* **Client:** A business subscribing to MyBizz and operating an isolated store and ledger inside a Client Instance.
* **Client Instance:** An isolated operational instance derived from the MyBizz master template.
* **Customer:** A buyer purchasing products or services from a Client on a Client Instance.
* **System Currency:** The immutable base currency set once by the Client during onboarding, matching the Client's home tax jurisdiction (`GBP`, `EUR`, `USD`, or `CAD`). The Client's Stripe account settles in the System Currency.
* **Tax Region Group A (MyBizz VAT):** Customers in the UK and the EU member states.
* **Tax Region Group B (Stripe Tax):** Customers in the US, Canada and every other country.
* **Credo:** Simple, secure, robust, fit for purpose.

---

## 2. Core Operating Rules

1. **No Stripe Currency Conversion:** MyBizz never uses Stripe Adaptive Pricing, Stripe checkout-time currency conversion or Stripe exchange rates. Stripe charges only amounts already priced by MyBizz.
2. **Client Jurisdictions:** MyBizz Clients are established in the EU, the US, the UK or Canada. Customers may be anywhere.
3. **Checkout Gateway:** Stripe Checkout is the sole online checkout gateway.
4. **Tax Ownership:**
   * **Group A (UK and EU):** MyBizz calculates VAT and passes the exact VAT rate to Stripe as a fixed, price-inclusive Stripe Tax Rate. Stripe Tax automatic calculation is off for these sessions.
   * **Group B (US, Canada, rest of world):** Stripe Tax automatic calculation adds sales tax at checkout.
5. **Tax Registration Thresholds:** Tax applies only where the Client holds an active registration:
   * **Group A:** The Client records each VAT registration (UK, EU One Stop Shop or individual EU country) in the Client dashboard (`is_vat_registered_in_region`).
   * **Group B:** The Client records each registration in Stripe Tax.
6. **Reference Standards:** **ISO 4217** for currency codes and minor-unit definitions; **ISO 3166-1 alpha-2** for country codes.
7. **Exchange Rate Source:** **Frankfurter** (`https://api.frankfurter.dev/v2`) is the single source for all exchange rates, storefront and ledger. Frankfurter is free for commercial use, requires no API key, and serves named official providers.
8. **Base Product Pricing:** Clients enter and store all catalog prices in the System Currency, excluding VAT/tax (`product.system_price`).
9. **Daily FX Table Sync:** A scheduled MyBizz job loads the latest Frankfurter rates into each Client Instance's `fx_rates` table once every 24 hours at a fixed UTC time.
10. **Localization Settings:** The Client dashboard holds two switches:
    * `localization_enabled`: sell in the Customer's local currency.
    * `auto_update_prices`: recalculate local prices from the latest daily rates. When off, the Client sets and edits each local price.
11. **Catalog Price Recalculation Script:** When `auto_update_prices` is on, the daily FX job recalculates all local prices from `product.system_price`.
12. **Daily VAT Table Sync:** A scheduled MyBizz job updates the `country_vat_rates` table once every 24 hours at a fixed UTC time from authoritative sources:
    * **EU:** European Commission Taxes in Europe Database (TEDB).
    * **UK:** GOV.UK published VAT rates.
13. **Catalog Display:** Group A Customers see prices including VAT where the Client is registered. Group B Customers see prices excluding tax.
14. **Stripe Charge:** Stripe charges the Customer the exact price MyBizz provides.

---

## 3. Technical & Accounting Safeguards

### 3.1 Storefront Exchange Rates (Commercial)
* Local net price = `round_minor(product.system_price * rate(system_currency -> local_currency))`, using Frankfurter blended rates.
* MyBizz passes the exact `unit_amount` and `currency` into Stripe Checkout (`price_data`). The Customer pays the exact catalog price.

### 3.2 Ledger Exchange Rates (Statutory)
When an order completes, MyBizz writes the `invoice` record in the System Currency (`invoice.system_amount`, `invoice.tax_amount_system`) and locks the rate in force at the invoice timestamp from the single Frankfurter provider assigned to the System Currency:

| System Currency | Frankfurter provider | Source |
|---|---|---|
| `GBP` | `HMRC` | HMRC monthly exchange rates |
| `EUR` | `ECB` | European Central Bank daily reference rates |
| `CAD` | `BOC` | Bank of Canada daily exchange rates |
| `USD` | `FRED` | Federal Reserve Bank of St. Louis daily rates |

Request format: `https://api.frankfurter.dev/v2/providers/{provider}/rates`.

### 3.3 Cash Settlement & Realized FX Gain/Loss
* **Stripe Settlement:** Each online payment is recorded in the `payments` table from the Stripe `BalanceTransaction`:
  * `amount` (gross, System Currency) as the settled amount.
  * `fee` as a separate Stripe fee expense line.
* **Offline Bank Transfers:** The Client enters the foreign amount paid, the exact System Currency amount credited on the bank statement, the settlement date and any bank fee (recorded as a separate expense line).
* **Realized FX Gain/Loss:** Calculated on settlement as:
  `Realized FX Gain/Loss = Settled Gross System Amount - Proportional Invoice System Amount`
* **Refunds and Chargebacks:** Paid in the currency the Customer paid in. Recorded at the exact System Currency amount deducted by Stripe (`BalanceTransaction.amount`), with the Stripe fee on its own line and any rate variance booked to realized FX gain/loss.

### 3.4 Group A VAT Logic (UK and EU)
* **Client registered for the Customer's country** (`is_vat_registered_in_region == true`):
  * Catalog price = `round_minor(local_net_price * (1 + country_vat_rate))`.
  * MyBizz creates or reuses a Stripe Tax Rate: `percentage = country_vat_rate`, `inclusive = true`, `country`, `tax_type = 'vat'`.
  * The Stripe Tax Rate is attached to each Checkout line item (`line_items[].tax_rates`).
* **Client not registered for the Customer's country:**
  * Catalog price = `local_net_price`. No Stripe Tax Rate is attached.
* **Business buyer, cross-border:** A Customer who enters a VAT number, verified as valid by MyBizz (EU: VIES; UK: HMRC VAT number check), and who is in a different country from the Client pays `local_net_price` with no VAT. The invoice states "Reverse charge: VAT to be accounted for by the recipient" and shows both VAT numbers.
* **VAT category:** `country_vat_rates` is keyed by ISO 3166-1 alpha-2 country code and tax category. Each product carries one tax category.

### 3.5 Group B Tax Logic (US, Canada, Rest of World)
* Catalog price = `local_net_price` (always excluding tax).
* Stripe Checkout receives `tax_behavior: 'exclusive'`, the product `tax_code` and `automatic_tax: { enabled: true }`.
* Stripe Tax adds tax only where the Client holds an active Stripe Tax registration.

### 3.6 Customer Country Lock
* The Customer confirms the country on the MyBizz checkout page before the Stripe session is created.
* The Stripe session uses that country only: `shipping_address_collection.allowed_countries = [country]` for physical goods; billing address collection required for all sales.
* After payment, if the Stripe billing or shipping country differs from the confirmed country, the order is flagged for Client review before fulfilment.

### 3.7 Minor-Unit Precision
* All database monetary columns use `DECIMAL(19,4)`; exchange rates use `DECIMAL(18,8)`.
* `round_minor` rounds half-up to the currency's ISO 4217 minor unit.
* Stripe `unit_amount` integers follow Stripe's currency table (`https://docs.stripe.com/currencies`), including its zero-decimal currencies and special cases.

---

## 4. End-to-End Execution Pipeline

1. **Daily FX Job:**
   * Fetch latest Frankfurter rates -> update `fx_rates`.
   * For every Client Instance where `auto_update_prices == true`, recalculate `product_localized_prices` from `product.system_price`.
2. **Daily VAT Job:**
   * Fetch latest UK and EU VAT rates -> update `country_vat_rates`.
3. **Storefront Session Resolution:**
   * Detect Customer country (ISO 3166-1 alpha-2) by geolocation or manual selector.
   * If `localization_enabled == false`, serve `system_currency`.
   * If `localization_enabled == true`, serve the regional currency (ISO 4217).
   * Apply Section 3.4 (Group A) or Section 3.5 (Group B).
4. **Stripe Checkout Creation:**
   * Confirm and lock Customer country (Section 3.6).
   * **Group A:** pass `currency`, `unit_amount` and the fixed inclusive Stripe Tax Rate; `automatic_tax` off.
   * **Group B:** pass `currency`, `unit_amount`, `tax_code`, `tax_behavior: 'exclusive'` and `automatic_tax: { enabled: true }`.
5. **Post-Payment Webhook Ingestion:**
   * Events: `checkout.session.completed` and, for delayed payment methods, `checkout.session.async_payment_succeeded`.
   * Each event ID is processed once; repeated deliveries are ignored.
   * Issue the `invoice` locked to the statutory rate (Section 3.2).
   * Fetch the Stripe `BalanceTransaction` -> record gross settled amount and fee on `payments` -> compute and store `realized_fx_gain_loss`.
