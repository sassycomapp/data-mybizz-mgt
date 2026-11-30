---
title: "spec-accounting-implementation"
updated: "2026-11-30"
doc-id: "mb-07b63bcf"
---
# Mybizz — Accounting Implementation Specification

**Scope:** Mybizz-wide. Every client instance, built from the master template. Covers currencies, exchange rates, tax through Stripe Tax, payments through Stripe and offline, refunds and chargebacks, realised exchange gains and losses, accounting records, reports and the accounting export.

**Concept and legal basis:** `C:\data-mybizz-mgt\business\mybizz-live\mybizz-accounting-system.md` states why each rule exists and the law and sources each rule rests on. This specification states what is built.

---

## 1. Fixed facts

1. Mybizz accepts clients based in the United States, Canada, the United Kingdom and the 27 EU member states. A client's customers may be anywhere.
2. Stripe is the only payment gateway. Each client connects its own Stripe account.
3. Stripe Tax is always on. The client instance calls the Stripe Tax API for every taxable document; the client instance holds no tax rules.
4. Offline payments (bank transfer, cheque) are recorded by hand.
5. Every money amount is stored as a whole number in the currency's ISO 4217 minor unit (cents for USD, GBP and EUR; whole units for JPY and KRW). All money arithmetic runs on the server in exact decimal arithmetic (Python `decimal`), rounding half up to the minor unit only when a stored amount is produced.

## 2. Client instance settings

Set at onboarding and never changed after confirmation:

| Setting | Values | Rule |
|---|---|---|
| `tax_country` | ISO 3166-1 alpha-2: `US`, `CA`, `GB`, or an EU member state | Required before the first document |
| `system_currency` | ISO 4217 | The currency of `tax_country` |
| `rate_source` | `hmrc_monthly`, `boc_daily`, `ecb_daily` | `GB` → `hmrc_monthly`; `CA` → `boc_daily`; `US` and every EU member state → `ecb_daily` |
| `rate_timing` | `latest_before_issue`, `previous_working_day` | `PL` → `previous_working_day`; every other tax country → `latest_before_issue` |

Set and changed by the client on the Settings page:

| Setting | Rule |
|---|---|
| Local currencies | Market by market (a set of countries): sell in the system currency, or in one local currency. A local currency must be on the regular list (section 3) and published by `rate_source` |
| Local prices | Per product or service and local currency, before tax. Where none is entered, the local price is the catalogue price converted at the client's own pricing rate and rounding |
| Stripe connection | The client's Stripe account; settlement currency must equal `system_currency` |

## 3. Currencies

1. **Regular list** (currencies both the ECB reference rates and Stripe cover): AUD, BRL, CAD, CHF, CNY, CZK, DKK, EUR, GBP, HKD, HUF, IDR, ILS, INR, ISK, JPY, KRW, MXN, MYR, NOK, NZD, PHP, PLN, RON, SEK, SGD, THB, TRY, USD, ZAR.
2. A currency is offered to a client instance only where the instance's `rate_source` publishes a rate for it.
3. **Stripe amount format:** amounts sent to Stripe are in the currency's minor unit (1000 = USD 10.00; 10 = JPY 10). ISK is sent as a two-decimal value whose decimals are always 00 (500 = ISK 5); the client instance multiplies whole ISK amounts by 100 for Stripe and divides by 100 on return.

## 4. Exchange-rate service

### 4.1 Sources

| `rate_source` | Endpoint | Quote | Fetch |
|---|---|---|---|
| `ecb_daily` | `https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml` | Units of each currency per 1 EUR | Daily after 16:00 CET |
| `hmrc_monthly` | `https://www.trade-tariff.service.gov.uk/exchange_rates/view/files/monthly_xml_{YYYY}-{M}.xml` (month without a leading zero) | Units of each currency per 1 GBP, for one calendar month | Monthly, after the penultimate Thursday, for the following month |
| `boc_daily` | Bank of Canada Valet API, `https://www.bankofcanada.ca/valet/observations/FX{CCY}CAD/json` | CAD per 1 unit of each currency | Daily after 16:30 ET |

### 4.2 Storage

Table `exchange_rates`, one row per source, date and currency:

| Column | Type | Notes |
|---|---|---|
| `source` | string | `ecb_daily`, `hmrc_monthly`, `boc_daily` |
| `rate_date` | date | Publication date; for `hmrc_monthly`, the first day of the month the rate applies to |
| `currency` | string | ISO 4217 |
| `rate` | string | The published figure, exactly as published (string, so no digits are lost) |
| `fetched_at` | datetime | |

Rows are written once and never changed.

### 4.3 Document rate lookup

`document_rate(from_currency, to_currency, issued_at)` returns the rate and the `exchange_rates` rows used:

1. `from_currency` = `to_currency` → rate 1.
2. `ecb_daily`, `latest_before_issue`: the latest `rate_date` published before `issued_at` (publication at 16:00 CET on `rate_date`).
3. `ecb_daily`, `previous_working_day`: the rate of the last ECB working day before the tax-point date.
4. `hmrc_monthly`: the rate for the calendar month of `issued_at`.
5. `boc_daily`: the rate for the date of `issued_at`; where none is quoted, the closest preceding date.
6. A pair not quoted directly is worked out through the source's base currency: rate(A→B) = quote(B) ÷ quote(A) for per-base quotes (ECB, HMRC); rate(A→B) = quote(A) ÷ quote(B) for CAD-per-unit quotes (Bank of Canada).
7. No rate available → the document cannot be issued; the user sees "Exchange rate not yet published; try again later".

## 5. Stripe Tax

### 5.1 Calls

| Moment | Call | Notes |
|---|---|---|
| Checkout and invoice issue | `POST /v1/tax/calculations` | Line items with amount, `tax_code` and `tax_behavior`; customer address; customer tax IDs where given |
| Payment succeeds (checkout) | `POST /v1/tax/transactions/create_from_calculation` | `reference` = the order or booking number |
| Invoice issued | `POST /v1/tax/transactions/create_from_calculation` | `reference` = the invoice number; transaction dated at the invoice date |
| Refund or credit | `POST /v1/tax/transactions/create_reversal` | `mode` `full` or `partial`; `reference` = refund number |

1. A calculation expires after 90 days; a transaction is created from it on the day of the sale or invoice issue.
2. The client instance calculates once when a document is saved, not on every edit.
3. Every product and service carries a Stripe `tax_code`, chosen by the client from Stripe's product tax codes.

### 5.2 Prices shown to consumers in the UK and the EU

1. **Display rate:** for each pair of (customer country, `tax_code`), the client instance makes one Stripe Tax calculation per day on a nominal amount and keeps the effective rate it returns. Product pages use this kept rate.
2. **Shown price** = catalogue or local price × (1 + display rate), rounded to the minor unit.
3. **Checkout:** the calculation for a UK or EU consumer uses `tax_behavior` = `inclusive` on the shown price, so the consumer pays exactly the price shown and Stripe Tax works the VAT out of it.
4. **Every other customer:** shown price = catalogue or local price; checkout calculation uses `tax_behavior` = `exclusive`, and the tax is added.
5. **Customer location:** the country selector on the public website sets the customer's country before prices are shown; the full address at checkout is used for the final calculation.

## 6. Documents

### 6.1 Fields on every document

`invoice`, `quotes`, `orders`, `bookings`, `customer_packages`, `expenses`:

| Column | Type | Notes |
|---|---|---|
| `currency` | string | ISO 4217 |
| amounts | number | Whole minor units of `currency` |
| `exchange_rate` | string | The document rate, `currency` → `system_currency`, exact |
| `exchange_rate_source` | string | `rate_source` and `rate_date` used |
| `system_amount` | number | Total × `exchange_rate`, whole minor units of `system_currency` |

### 6.2 Invoice

| Column | Type | Notes |
|---|---|---|
| `tax_amount` | number | From Stripe Tax, minor units of `currency` |
| `tax_amount_system` | number | `tax_amount` × `exchange_rate`, minor units of `system_currency`; printed on the invoice |
| `tax_calculation_id` | string | Stripe Tax calculation |
| `tax_transaction_id` | string | Stripe Tax transaction |
| `pdf_url` | string | The issued PDF |

1. Draft: editable; no rate stamped.
2. Issue: Stripe Tax calculation → document rate → `system_amount` and `tax_amount_system` fixed → Stripe Tax transaction created → PDF generated. After issue, these fields never change.
3. The PDF shows every amount in `currency`, and, where `currency` ≠ `system_currency`, the tax total and invoice total in `system_currency` with the rate and its source.

## 7. Payments

### 7.1 Fields (`payments`)

| Column | Type | Notes |
|---|---|---|
| `kind` | string | `payment`, `refund`, `chargeback` |
| `method` | string | `stripe`, `bank_transfer`, `cheque` |
| `currency`, `amount` | string, number | What the customer paid, minor units |
| `system_amount` | number | Settled amount in `system_currency`, minor units |
| `actual_rate` | string | `system_amount` ÷ `amount` (Stripe: the Balance Transaction `exchange_rate`) |
| `fee` | number | Stripe fee or bank charge, minor units of `system_currency` |
| `status` | string | `pending`, `succeeded`, `awaiting_conversion`, `failed` |
| `invoice_id` / `order_id` / `booking_id` | link | What the payment settles |
| `original_payment_id` | link | For `refund` and `chargeback` |
| `realised_fx_gain_loss` | number | Section 7.4, minor units of `system_currency` |
| `gateway_reference` | string | Stripe Charge or Refund id |
| `balance_transaction_id` | string | Stripe Balance Transaction id |

### 7.2 Stripe events

| Event | Action |
|---|---|
| `payment_intent.succeeded` | Read the charge's Balance Transaction: `amount` → `system_amount`, `fee` → `fee`, `exchange_rate` → `actual_rate`. Where the Balance Transaction `currency` ≠ `system_currency`, set `status` = `awaiting_conversion` |
| `charge.refunded` | Create a `refund` row from the refund's Balance Transaction; create the Stripe Tax reversal |
| `charge.dispute.created` | Create a `chargeback` row from the dispute's Balance Transaction, with the dispute fee in `fee` |
| `charge.dispute.closed` | Status `won`: record the reinstated funds from their Balance Transaction. Status `lost`: the chargeback stands; create the Stripe Tax reversal |

Every webhook is verified by its Stripe signature before any record is written.

### 7.3 Offline payments

The user enters: foreign amount paid, system-currency amount credited (exactly as the bank statement shows), settlement date, bank charge. The client instance sets `actual_rate` = `system_amount` ÷ `amount`.

An `awaiting_conversion` payment is completed the same way, when the client enters the system-currency amount received.

### 7.4 Realised exchange gain or loss

Calculated when a payment, refund or chargeback reaches a final status (not `awaiting_conversion`):

- Payment: `realised_fx_gain_loss` = `system_amount` − (document `system_amount` × `amount` ÷ document foreign total)
- Refund or chargeback: `realised_fx_gain_loss` = (original payment `system_amount` × refunded `amount` ÷ original `amount`) − refund `system_amount`

Where `currency` = `system_currency`, the result is 0.

## 8. Expenses

1. Paid at once: `system_amount` = the amount the card or bank charged, entered from the statement.
2. Unpaid bill: `exchange_rate` stamped on the receipt date; the later payment follows section 7.3, and section 7.4 gives the gain or loss.

## 9. Reports

All reports use `system_amount`, `tax_amount_system`, `fee` and `realised_fx_gain_loss`:

1. Profit and loss by month, with a line "Realised exchange gains and losses".
2. Outstanding invoices.
3. Tax collected (invoices) and tax paid (expenses).
4. Customer statements.

## 10. Export to Wave, Xero and QuickBooks

1. One file set per package per period.
2. Each invoice carries its `currency`, amounts, `exchange_rate` and `tax_amount_system`.
3. Each payment carries its `currency`, `amount`, `system_amount` and `actual_rate`.
4. Wave converts foreign-currency invoices at its own XE.com rate and accepts a custom rate only on payments; the Wave export therefore carries foreign-currency invoices at Wave's rate, and the realised gain or loss shown in Wave can differ from the client instance's figure.
5. Each package's import format is specified in the export specification of the application that builds the export.

## 11. Onboarding steps

1. Tax country → `system_currency`, `rate_source`, `rate_timing` set and locked.
2. Stripe account connected; settlement currency checked equal to `system_currency`.
3. Stripe Tax registrations entered by the client in Stripe.
4. The Stripe Tax fee and filing options shown to the client.
5. EU clients shown the notification duty for the ECB rate where the member state requires it.

## 12. Acceptance tests

1. Each `rate_source` lookup returns the published rate for the correct date, including weekend, holiday and pre-publication cases, and the Poland `previous_working_day` case.
2. A cross rate through the base currency matches a hand calculation to 8 significant figures.
3. An issued invoice's `exchange_rate`, `system_amount` and `tax_amount_system` cannot change.
4. A UK or EU consumer pays exactly the price shown on the product page.
5. A Stripe payment's `system_amount`, `fee` and `actual_rate` equal its Balance Transaction.
6. A payment settled in a foreign currency is `awaiting_conversion` and stays out of the gain or loss until completed.
7. The worked example (USD 1,000 invoice at 0.80; GBP 790.00 received) gives a realised loss of GBP 10.00.
8. A partial refund reverses the matching share of tax in Stripe Tax and records its own gain or loss.
9. An ISK amount reaches Stripe multiplied by 100 and returns divided by 100.
10. A webhook with an invalid signature writes nothing.
