---
title: "mybizz-accounting-system"
updated: "2026-11-30"
doc-id: "mb-d9521ea4"
---
# Mybizz Accounting System — Concept and Legal Basis

This document sets out what the Mybizz accounting system is, why each rule exists, and the legal and technical sources each rule rests on. Every client instance runs the system from the master template. The development specification that builds the system is `spec-accounting-implementation.md` in `project-library-global/specifications-global`.

## 1. Parties and terms

- **Mybizz:** the company (Mybizz-Live Ltd). Mybizz has clients, never customers.
- **Client:** a subscriber to Mybizz. Each client runs its own online business in its own client instance.
- **Client instance:** the client's copy of the Mybizz master template.
- **Customer:** a person who buys products or services from a client in the client's instance. Clients and client instances have customers, never clients.
- **Consumer:** a customer buying for private use, not for a business.
- **Pronouns:** the document never uses "we", "us", "they" or "them". Every sentence names the party it means.
- **Tax country:** the country in which the client's business is registered for tax.
- **System currency:** the one currency a client instance keeps its books in: the currency of the tax country.
- **Foreign currency:** any currency other than the system currency.
- **Catalogue price:** the price the client enters for a product or service: once, before tax, in the system currency.
- **Local price:** the price of a product or service in a local currency, for a market the client sells to in that currency.
- **Rate source:** the official published exchange rate a client instance uses, fixed by the tax country.
- **Document rate:** the rate from the rate source stamped on a document on its date.
- **Settled amount:** the system-currency amount that actually reached, or left, the client's Stripe balance or bank account.
- **Realised exchange gain or loss:** the difference between the settled amount of a payment and the amount the invoice recorded for the same money.

## 2. Operating environment

### 2.1 Where Mybizz operates

1. Mybizz accepts clients based in the United States, Canada, the United Kingdom and the 27 member states of the European Union.
2. A client's customers may be anywhere.
3. The accounting system covers only transactions between clients and their customers. Transactions between Mybizz and its clients are outside it.

### 2.2 Payment

1. Stripe is the one payment gateway built into every client instance. Each client holds its own Stripe account and accepts Stripe's terms directly.
2. Clients may also accept offline payments: bank transfers and cheques.
3. Clients may give customers payment terms, such as 30 days on invoice.
4. Refunds and chargebacks are standard business operations, handled under Stripe's rules.
5. Stripe's rules, regulations and standard methods of operation apply to every Stripe transaction and are not negotiable.

Stripe accepts businesses based in all 27 EU member states, the United Kingdom, Canada and the United States (Stripe global availability list).

### 2.3 Tax engine

1. Stripe Tax is built into every client instance and is always on. Stripe Tax calculates the sales tax, VAT or GST on every checkout and every invoice, whatever the payment method, including offline payments.
2. Mybizz holds no tax rules of its own.
3. Registering for tax, and filing and paying tax returns, are the client's own legal duties. Stripe Tax's subscription plan (Tax Complete) can file returns for the client through Stripe's filing partners.

Stripe Tax is available to businesses based in the EU, the United Kingdom, Canada and the United States, and calculates tax on sales to customers in those places (Stripe Tax supported countries). The Stripe Tax API works with payments taken outside Stripe (Stripe Tax: off-Stripe payments).

### 2.4 Tax country and system currency

1. Each client confirms its tax country at onboarding. The tax country sets the system currency and the rate source.
2. Once confirmed, the tax country, the system currency and the rate source never change.

## 3. Tax: what the client must know

### 3.1 Registration

1. A business registers for tax in a place only when the business has an obligation there, normally once its sales pass that place's threshold.
2. United States: sales tax registration thresholds for remote sellers range from USD 100,000 in sales or 200 transactions in most states to USD 500,000 in California, New York and Texas (Stripe Tax).
3. European Union: a single EU-wide threshold of EUR 10,000 a year applies to an EU-established seller's distance sales of goods and electronic services to consumers in other member states; below it, the seller may charge its home country's VAT (European Commission, VAT One Stop Shop).
4. Above the threshold, the One Stop Shop lets a seller register in one member state and declare and pay VAT on all distance sales to consumers across the EU (European Commission, VAT One Stop Shop).
5. Stripe Tax monitors the client's sales against these thresholds and alerts the client when a registration is needed.

### 3.2 When tax is charged

1. Stripe Tax charges tax only where the client has told Stripe Tax that the client is registered. Where the client is not registered, Stripe Tax adds no tax.
2. Stripe Tax determines the tax from the customer's location and the product's tax code.
3. A business customer that gives a valid tax ID is handled by Stripe Tax's reverse-charge rules.

### 3.3 Cost of Stripe Tax to the client

1. Stripe Tax fees are based on the client's location, not the customer's (Stripe Tax pricing).
2. For a UK client using the Stripe Tax API: 40p per transaction, charged only where the client is registered to collect tax; each transaction includes 10 calculation calls, and each further call costs 4p (Stripe Tax pricing, United Kingdom).
3. A client registered nowhere pays no Stripe Tax fee.
4. Stripe Tax's filing subscription (Tax Complete) starts at £70 a month for a UK client (Stripe Tax pricing, United Kingdom).
5. Onboarding tells each client the Stripe Tax fee in the client's own currency.

## 4. Prices

### 4.1 How the client sets prices

1. The client enters each catalogue price once, before tax, in the system currency.
2. On the Settings page, the client chooses, market by market, whether to sell in the system currency or in that market's local currency, and sets the local prices.

### 4.2 What the customer sees

| Customer | Currency shown | Tax in the price shown |
|---|---|---|
| Consumer in the UK or the EU | The local currency where the client sells in it to that market; otherwise the system currency | Included: catalogue or local price plus the customer's VAT, where the client is registered to charge it |
| Every other customer | Same rule | Excluded; Stripe Tax adds the tax at checkout |

1. UK law requires every price shown to a consumer to include VAT and any other compulsory taxes (Price Marking Order 2004).
2. EU law defines the selling price shown to consumers as the final price including VAT and all other taxes (Directive 98/6/EC, Article 2).
3. Showing prices before tax, with tax added at checkout, is the norm in the United States and Canada.
4. Because VAT is added to the catalogue price, consumers in different countries may pay different totals for the same product, and the client always receives the same amount before tax.

## 5. Accounting standard

### 5.1 One method for every country

IFRS (IAS 21), US GAAP (ASC 830) and UK FRS 102 (section 30) measure a foreign-currency transaction the same way:

1. The transaction is recorded in the functional currency (the system currency) at the spot rate on the transaction date. FRS 102 and IAS 21 allow a rate that approximates the spot rate, such as an average for a week or a month, where rates do not fluctuate significantly.
2. Cash, when it settles, is recorded at what was actually received.
3. The difference between the two is a realised exchange gain or loss in profit and loss.

A client that keeps cash-basis books uses only the settled amount of each payment. The same records serve accrual and cash-basis clients in every country.

### 5.2 Records the client instance keeps

| Group | Records |
|---|---|
| Sales | Quotes and their lines; orders for delivered work; packages customers have bought; bookings and their prices |
| Invoices | Every invoice and every invoice line, issued as a PDF |
| Money received and refunded | Every payment and every refund: Stripe, or recorded by hand for an offline payment |
| Money spent | Every expense of the business, sorted into categories the client can edit |
| Time worked | Hours a team member worked that can be billed on an invoice |

### 5.3 Reports the client instance produces

1. Profit and loss, month by month, with realised exchange gains and losses on their own line.
2. Outstanding invoices.
3. Tax collected and tax paid.
4. Customer statements.
5. One-click export of a period's full books to Wave, Xero or QuickBooks. Each package calculates realised exchange gains and losses from the invoice rate and the payment rate (Wave, Xero and QuickBooks help centres). Xero and QuickBooks accept a rate entered on an invoice and on a payment; Wave accepts a custom rate on payments only and converts foreign-currency invoices at its own XE.com rate (Wave help centre).

## 6. Exchange rates

### 6.1 Two kinds of amount

1. **Documents** (invoices, quotes, orders, bookings, packages, unpaid expenses) carry no cash yet. A document is converted to the system currency at the document rate.
2. **Cash** (payments, refunds, chargebacks) is recorded at the settled amount.

### 6.2 Rate source by tax country

The tax on a foreign-currency invoice must be shown in the system currency at a rate the client's tax authority accepts.

| Tax country | System currency | Rate source | Document rate | Legal basis |
|---|---|---|---|---|
| United Kingdom | GBP | HMRC monthly exchange rates | The HMRC rate for the month of the document date | VAT: the HMRC period rate is a permitted conversion method (VAT Notice 700, tertiary legislation). Accounts: FRS 102 permits a rate that approximates the spot rate |
| Canada | CAD | Bank of Canada daily exchange rates | The Bank of Canada rate for the document date; where none is quoted, the closest preceding day | Income tax: "relevant spot rate", Income Tax Act s. 261 and Folio S5-F4-C1. GST/HST: the Bank of Canada is an acceptable source (GST/HST Memorandum 3-6) |
| United States | USD | ECB daily reference rates | The latest ECB rate published before the moment the document is issued | The IRS has no official rate and accepts any posted rate used consistently |
| EU member states | The member state's currency | ECB daily reference rates | The latest ECB rate published before the moment the document is issued; in Poland, the ECB rate of the last working day before the tax point | VAT Directive Article 91(2): every member state must accept the latest ECB rate; Polish VAT Act art. 31a |

1. A rate between two currencies that the rate source does not quote against each other is worked out through the source's base currency: the euro for the ECB, sterling for HMRC, the Canadian dollar for the Bank of Canada.
2. An EU member state may require a business to notify it that the business uses the ECB rate. Onboarding tells an EU client to do so where the client's member state requires it.
3. A currency is offered to a client only where the client's rate source publishes a rate for it.

### 6.3 Publication of each rate source

| Rate source | Publication |
|---|---|
| ECB | Around 16:00 CET on every working day, except TARGET closing days; 29 currencies against the euro. The ECB publishes the rates for information; the client instance uses them to translate records and tax figures, not to exchange money |
| HMRC | On the penultimate Thursday of every month, for the whole of the following calendar month, as at midday the day before publication; in CSV and XML, and through the UK Trade Tariff API |
| Bank of Canada | Once each business day by 16:30 ET, as daily averages; one unit of the foreign currency expressed in Canadian dollars; through the Valet API |

## 7. Rules

### Rule 1 — Documents and the tax point

1. When a client issues an invoice, or records a quote, order, booking, customer package or expense, the client instance stamps the document rate on the document.
2. The invoice's system-currency total and system-currency tax are fixed on the invoice date (the tax point) at the document rate, and never change, whenever the customer pays.
3. The tax amounts on the invoice come from Stripe Tax.
4. Quotes, orders, packages and bookings are converted at the document rate on their creation date, as an indication only; no cash moves and no gain or loss arises.

### Rule 2 — Cash is recorded at the settled amount

1. **Stripe payment:** recorded at the amount on the payment's Stripe Balance Transaction, which is in the client's settlement currency, with Stripe's exchange rate and fee.
2. **Offline payment:** the client enters the foreign amount the customer paid, the system-currency amount credited exactly as the bank statement shows it, the settlement date and any bank charge. The client instance works out the actual rate.
3. **Payment that settles in a foreign currency** (where the client has set up Stripe settlement in an additional currency): marked "awaiting conversion" until the client enters the system-currency amount received when the money is converted.

The bank statement and the Stripe balance are the real cash, so the books match the bank to the cent.

### Rule 3 — Realised exchange gain or loss

Realised gain or loss = settled amount − (invoice system amount × foreign amount paid ÷ invoice foreign total)

The formula is proportional, so part payments and instalments work the same way as full payments.

Example: an invoice for USD 1,000 is issued on Day 1 at a document rate of 0.80, so the invoice's system amount is GBP 800.00. The customer pays USD 1,000 on Day 30 and GBP 790.00 reaches the bank. Realised loss = 790.00 − (800.00 × 1,000 ÷ 1,000) = GBP −10.00.

### Rule 4 — Refunds and chargebacks

1. The customer is refunded in the currency the customer paid in.
2. When a converted payment is refunded or disputed, Stripe converts the amount back at the exchange rate of the refund or dispute date (Stripe: disputes and refunds). Stripe debits a dispute fee during a dispute, and does not return the original payment's processing or conversion fees on a refund.
3. The client instance records the exact system-currency amount Stripe takes from the client's balance, and records the difference from the original payment's settled amount (in proportion to the part refunded) as a realised exchange gain or loss.
4. The refunded tax is reversed in Stripe Tax.

### Rule 5 — Expenses

1. An expense paid at once by card or bank is recorded at the system-currency amount the card or bank actually charged.
2. An expense recorded as an unpaid bill is converted at the document rate on its receipt date. When the bill is paid, the payment is recorded at the settled amount, and the difference is a realised exchange gain or loss, as in Rule 3.

## 8. Record matrix

| Record or event | Amount in the system currency | Realised gain or loss |
|---|---|---|
| Quotes, orders, packages, bookings | Document rate on the creation date (indicative) | No |
| Customer invoice | Document rate on the invoice date; tax fixed at the same rate | No; sets the baseline |
| Expense paid at once | Amount the card or bank actually charged | No |
| Expense as an unpaid bill | Document rate on the receipt date | Yes, when paid |
| Stripe payment | Settled amount from the Balance Transaction | Yes: settled amount − invoice share |
| Payment settled in a foreign currency | "Awaiting conversion" until the client enters the settled amount | Yes, once entered |
| Offline payment | Settled amount from the bank statement | Yes: settled amount − invoice share |
| Refund or chargeback | Settled amount Stripe deducted | Yes: settled amount − original payment share |

## 9. Onboarding instructions to the client

1. Confirm the tax country; the system currency and the rate source follow from it.
2. Connect the client's own Stripe account, with the system currency as its settlement currency and no additional settlement currencies.
3. Enter the client's tax registrations in Stripe Tax. Until the client is registered somewhere, Stripe Tax charges no tax and no fee.
4. Read the Stripe Tax fee and filing options, in the client's own currency.
5. Where the client is in an EU member state that requires it, notify the tax authority that the client uses the ECB rate.

## 10. Sources

- Stripe: global availability; supported currencies; Balance Transaction object; event types; disputes and refunds; Stripe Tax overview, supported countries, off-Stripe payments, standalone Tax API, Tax Transactions API, pricing (United Kingdom).
- European Central Bank: euro foreign exchange reference rates.
- HMRC: VAT tertiary legislation (valuation); foreign currency transactions and VAT; UK Trade Tariff exchange rates.
- Bank of Canada: daily exchange rates; Valet API.
- Canada Revenue Agency: GST/HST Memorandum 3-6; Income Tax Folio S5-F4-C1; Income Tax Act s. 261.
- Internal Revenue Service: foreign currency and currency exchange rates.
- European Union: VAT Directive 2006/112/EC, Article 91; Directive 98/6/EC on price indication; European Commission VAT One Stop Shop.
- United Kingdom: Price Marking Order 2004 and government guidance.
- Polish VAT Act, art. 31a.
- Accounting standards: IAS 21; ASC 830; FRS 102 section 30.
- Xero, QuickBooks Online and Wave help centres: multicurrency and exchange rates.
- ISO 4217 currency codes and minor units.
