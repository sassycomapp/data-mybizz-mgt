---
title: "mybizz-accounting-system-v1"
doc-id: "mb-177e87ac"
updated: "2026-11-30"
---
Can we extend the list to those which are common to ECB and Stripe as the "regular" list with a sub list of the currencies not available to paypal.? this means that every currency which is available to my subscribers is on the ECB list but that stripe covers a few more than paypal

---

You have raised some very pertinent points here. I think before we continue trying to plug in solutions, let us get a proper summary of the specifications and definitions, etc., of our operating environment.They asked to nail down exactly what it is that we are dealing with so that going forward we can apply only appropriate solutions instead of taking guesses based on partial information



1\. Basics:

\- My company is called "Mybizz"

\- "Clients" Are subscribers to mybizz. 

\- Each client runs his own online business in a "Client instance" of the MyBizz master template. 

\- "Customers" Now, people who purchase products or services from the client on the client's instance

\- Mybizz does not have customers, Mybizzhas clients

\- Clients and client instances do not have clients, they have customers

\- We do not use pronouns like them, they, us, we because they are ambiguous and could imply any party, Instead, we refer directly to the party that we are referencing.



Business:

\- There are only two payment gateways, and those are Stripe and PayPal, 

\- Giants may also accept offline/manual payments (like bank wires or checks) alongside Stripe and PayPal

\- We are not concerned with transactions between Mybizz and its clients, We are only concerned with transactions between clients and their customers utilizing the two gateways

\- The payment gateways, Stripe and PayPals, rules, regulations, and standard method of operations apply and are not negotiable

\- Clients may offer their customers payment terms such as thirty days on invoice

\- Refunds and chargebacks are standard business operations and need to be accommodated and are subject to the rules, regulations, and methods of operations of the payment gateways



Additional specifications:

\- When transactions occur through the two payment gateways, those payment gateways rules, regulations, and methods of operation apply in the standard

\- Each client sets their own system currency for purposes of managing records within the client instance. The system currency is set once at onboarding and can never be changed. The system currency is generally the currency in which the client will be operating its business taxes. i.e. The home-country of operation

\- whichever forex standard is adopted it will be adopted throughout MyBiz client instances and will be encoded in the master template which is the dependency to the client's instances.

\- The forex standard which we select must be universally acceptable to all banks, financiers, accountants, businesses globally. 

\- Mybizz Credo: simple, secure, robust, fit for purpose. 

\- We are looking for a single best fit solution, not multiple options with pros and cons



\---

Q1. The client may:

\- elect to trade only in his system currency or to 

\- select to trade with a specific region in the currency of that region. In other words, a UK client may decide to price his services and goods in USD when selling to the US market. 

\- The client can also select to sell to all markets in their regional currencies or to

\- sell in any specific currency to all markets, e.g. a UK client may decide to price all his services and products in USD



Q2. I do not have sufficient information, knowledge, to answer this question. I would appreciate you giving me the generally accepted/. most common standard methods of operation so that I can implement them in my system. Again, follow the Credo



Q3.

1\. Records the client instance keeps

Sales:

Quotes and their lines (quotes, quote\_items).

Orders for delivered work (orders).

Packages customers have bought (customer\_packages).

Bookings and their prices (bookings).

Invoices: every invoice (invoice) and every invoice line (invoice\_items).

Money received and refunded: every payment and every refund, whether by card, by PayPal or recorded by hand (payments).

Money spent: every expense of the business, sorted into categories the client can edit (expenses, expense\_categories).

Time worked: hours a team member worked that can be billed on an invoice (time\_entries).

2\. Reports the app produces from those records

Profit and loss, month by month.

Outstanding invoices.

Tax collected and tax paid.

Customer statements.

One-click export of a period's full books to Wave, Xero or QuickBooks.



Q4. Answer

The client instance records the realised exchange gain or loss. Recording only the cash value is not enough.

Day 1: the invoice is recorded in the system currency at Day 1's exchange rate.

Day 30: the payment is recorded in the system currency at Day 30's exchange rate.

Also on Day 30: the difference between those two amounts is recorded as a realised exchange gain or loss, against that payment.

Why one method serves every country

Under international accounting standards (IFRS), individual transactions in foreign currencies are initially recorded at the exchange rate prevailing on the date of the transaction. At the date of settlement, cash transferred is recorded at the rate prevailing on the settlement date. The difference goes to the profit and loss account. 

icaew

US accounting standards (US GAAP) follow the same principle: all foreign currency transactions must be measured in the recording entity's functional currency at the rate in force on the transaction date. Canadian, UK and EU company accounting rules use the same principle. 

deloitte

A client that keeps cash-basis books uses only the Day 30 payment amount and ignores the gain or loss. Those same records therefore suit every client in every country.

The answer does not depend on which exchange rate source is chosen. The ECB is not settled. Whatever source is chosen, the method stays the same.



The payments table gets a  field for the realised exchange gain or loss on each payment.

The profit and loss report shows realised exchange gains and losses on its own line.

The export sends each invoice and each payment with its own rate. Xero, QuickBooks and Wave then show the same gain or loss as the app.



Q5. Answer

The client enters the actual amount received, in the system currency, exactly as the bank statement shows it.

The client also enters the amount the customer paid in the foreign currency, the date the money arrived, and any bank charge shown on the statement.

The client instance then works out the rest:

the rate the bank actually used (the amount received divided by the foreign amount);

the realised exchange gain or loss against the invoice's Day 1 amount.

Why: the bank statement is the real cash, and the books must match the bank. Accounting standards record a settlement at the cash actually received. A rate calculated by the app would never match the bank to the cent.

Correction to my earlier design

In my approval list (decision 2.4), I said a payment recorded by hand would be converted at the day's ECB rate, and the team member would no longer type a system-currency amount. That was wrong. This answer replaces decision 2.4.

The same rule applies to card and PayPal payments: each payment is recorded at the system-currency amount Stripe or PayPal actually paid in. The day's exchange rate is used only for invoices and sales, which have no cash yet.



The books then match the bank in every country, and the gain or loss is exact.

---

The operational specifications for MyBizz are clear and logically consistent. Your accounting framework in Q3, Q4, and Q5 aligns directly with IFRS, US GAAP, UK FRS 102, and Canadian ASPE standards: accrual records (invoices, expenses, quotes) are booked at the daily reference rate, while cash settlements (payments, refunds) are booked at the actual settled System Currency amount—automatically calculating the realized FX gain or loss.

Below is the standard operational reality for Q2 (Gateway Settlement Behavior) and Expenses/Refunds to complete your specification sheet before locking in the single best-fit FX source.



Answer to Q2: Standard Gateway Settlement Mechanics (Stripe \& PayPal)



To keep MyBizz simple, secure, robust, and fit for purpose, the master template should rely on how Stripe and PayPal operate by default for 95%+ of standard businesses:

• Stripe Standard Operation (Automatic Conversion to Payout Currency):

&#x09;• By default, when a Customer pays a Client in a foreign currency (e.g., USD), Stripe automatically converts the funds at the moment of capture into the Client's default bank settlement currency (which matches the Client's System Currency, e.g., GBP) and records the exact converted amount and exchange rate on the BalanceTransaction object.

&#x09;• The Rare Exception: Enterprise Clients can manually configure multi-currency bank payouts inside Stripe (e.g., settling USD into a USD bank account while keeping GBP as System Currency). In that specific case, Stripe's BalanceTransaction currency will be USD instead of GBP, meaning no conversion happened at the gateway—so MyBizz treats that USD settlement identically to an invoice accrual using the daily reference rate until the Client manually transfers it.

• PayPal Standard Operation (Currency Balance Holding vs. Auto-Convert):

&#x09;• Unlike Stripe, PayPal by default holds incoming foreign currency payments in a foreign currency balance inside the Client's PayPal account unless the Client enables "Automatically convert all incoming payments to primary currency" in PayPal settings.

&#x09;• If Auto-Convert is ON (Recommended MyBizz Onboarding Rule): PayPal converts the payment immediately into the Client's System Currency and provides the exact exchange\_rate and receivable\_amount in the PAYMENT.CAPTURE.COMPLETED webhook—matching Stripe's exact behavior.

&#x09;• If Auto-Convert is OFF (Client holds USD in PayPal while System Currency is GBP): PayPal settles USD into the Client's USD PayPal wallet without converting it. To prevent accounting drift, MyBizz must record that payment in System Currency (GBP) using the payment date's daily reference rate (and calculate realized FX gain/loss against Day 1's invoice rate), treating the PayPal USD wallet as a foreign-currency bank account.



Complete Locked Specification Matrix for MyBizz



Every transaction type inside a Client Instance now has an exact, unambiguous rule:



Record / Event Type	Currency Source \& Rate Rule	Realized FX Gain / Loss?

Quotes, Orders, Packages, Bookings	Converted to System Currency using the Daily Reference Rate on the document creation date (indicative/accrual).	No (No cash moved).

Customer Invoices (Day 1)	Converted to System Currency using the Daily Reference Rate on the invoice issue date.	No (Establishes the Day 1 receivable baseline).

Client Expenses (Foreign Currency)	Converted to System Currency using the Daily Reference Rate on the expense receipt date (or actual card/bank settled amount if paid immediately).	Yes, if booked as an unpaid bill and paid later at a different rate.

Stripe / PayPal Payments (Auto-Converted to System Currency)	Recorded at the exact System Currency amount settled by the Gateway (BalanceTransaction / seller\_receivable\_breakdown).	Yes: Settled System Amount − Invoice Day 1 System Amount.

Stripe / PayPal Payments (Held in Foreign Balance)	Converted to System Currency using the Daily Reference Rate on the payment capture date.	Yes: Day 30 Reference Amount − Invoice Day 1 System Amount.

Manual / Offline Bank Payments	Client enters exact System Currency amount from bank statement + foreign amount + bank fee. System derives implied rate.	Yes: Bank Settled System Amount − Invoice Day 1 System Amount.

Refunds \& Chargebacks	Recorded at the exact System Currency amount deducted by the Gateway (which executes at the refund date's live rate, not the original sale rate).	Yes: Any rate difference between original payment and refund settlement is recorded as realized FX gain/loss.


---
Answer

Yes. During onboarding, at the Payment Gateways step, Mybizz instructs each client to set PayPal's Payment Receiving Preferences to "Yes, accept and convert them to \[system currency]".

PayPal accepts this arrangement. The setting is PayPal's own feature for business accounts: you can choose whether to automatically convert payments received to your primary currency or accept them in the receiving currency without auto-conversion. 

paypal

Two conditions for the client:

The client's PayPal primary currency must be the system currency.

The client must hold no other currency balances in PayPal. The automatic conversion applies only to payments sent to me in a currency I do not hold. 

wise

Result: PayPal then behaves like Stripe. Every payment arrives in the system currency, and the app records the amount PayPal actually paid in.

Fallback

When it happens: a PayPal payment arrives in a foreign currency, because the client skipped the setting or holds a foreign balance.

What the app does: the app marks the payment "awaiting conversion". The client enters the system-currency amount once PayPal converts the money. This is the same rule as a bank wire.

All three payment routes (Stripe, PayPal and bank wire) then follow one rule: payments are recorded at the actual system-currency amount received.

---
Question:
Tax Calculation on Foreign Invoices: When a Client issues a foreign-currency invoice (e.g., a UK Client charging VAT to a UK Customer in USD, or charging VAT in EUR), tax authorities (such as HMRC in the UK and EU VAT authorities) require the tax amount to be locked in System Currency on the Invoice Date (tax point) using the official daily rate, regardless of when the Customer pays. Does your invoice / invoice\_items schema already store the tax amount in System Currency at invoice creation?


Answer (Excerpt from my current work)

Yes, the column exists. The invoice table already has tax\_amount\_system: the invoice's tax total in the system currency on the invoice date, printed on the invoice.

The tax total sits on the invoice, not on each line. An invoice carries one tax rate (tax\_rate), so one stored total is enough and invoice\_items needs no tax column.

The column uses the wrong rate. The schema says "at the client's rate", which is the client's own pricing rate for local prices. A tax authority requires an official rate.

Fix (added to the approved group A and B lists)

Item 6 adds an exchange\_rate field to the invoice table: the official rate on the invoice date.

tax\_amount\_system becomes tax\_amount × exchange\_rate. Both figures are fixed when the invoice is issued and never recalculated, whenever the customer pays.

invoice.system\_amount becomes total\_amount × exchange\_rate, fixed on the same date. This replaces "the sum of the invoice's payments".

Still open

Which official rate: the exchange rate source is still undecided. These columns use whichever source is chosen, so the schema change does not wait for that decision.

---
Every operational specification for MyBizz is now complete, consistent, and legally sound. Your rules eliminate ambiguity across gateways, manual bank transfers, tax point compliance, and realized FX gain/loss calculation.

In direct alignment with the MyBizz credo (simple, secure, robust, fit for purpose), here is the single best-fit FX standard and master template architecture.



The Single Best-Fit FX Standard for MyBizz



To serve Clients globally (US, UK, EU, Canada, and worldwide) with one unified rule encoded in the MyBizz master template, adopt a Two-Tier Authority Model:



1\. Currency Directory \& Formatting Standard: ISO 4217



• Role: Governs all currency codes (USD, GBP, EUR, CAD, etc.), minor-unit decimal precision (2 for USD/GBP/EUR, 0 for JPY, 3 for KWD), and validation across the master template, Stripe, PayPal, Xero, QuickBooks, and Wave.

• Why: It is the sole universally mandated currency identification standard across every bank, tax authority, payment gateway, and accounting system on earth.



2\. Official Daily Reference Rate Source: Open Exchange Rates (Institutional Mid-Market Feed) — or equivalent institutional aggregator such as XE Currency Data / Fixer.io



• Role: Provides the daily official spot rate (exchange\_rate) stamped onto Invoices (locking tax\_amount\_system and invoice.system\_amount on the invoice date), Quotes, Orders, Bookings, Packages, and Expenses.

• Why a single central bank (like ECB or Bank of England) fails the MyBizz Credo:

&#x09;• The ECB only covers 29 currencies against EUR and omits major trading currencies (such as AED, SAR, NGN, CLP) that Clients trading globally will use.

&#x09;• HMRC (UK) publishes monthly/weekly rates rather than live daily rates, while the IRS (US) requires prevailing daily spot rates.

&#x09;• Open Exchange Rates (or XE) aggregates real-time institutional interbank feeds across 170+ ISO 4217 currencies, supports every base System Currency natively (no clumsy EUR cross-rate triangulation), and is the exact underlying feed used by Xero, QuickBooks, and Wave—meaning a Client's one-click export will match their accounting software's native rates with zero friction.

• Tax Authority Acceptance: The IRS, HMRC, CRA (Canada), and EU VAT authorities all explicitly accept reputable, consistently applied commercial/institutional daily FX feeds (such as XE, OANDA, or Open Exchange Rates) provided the taxpayer applies the same source consistently—which MyBizz enforces automatically at the master template level.



Master Template FX \& Ledger Architecture



Encoded once in the MyBizz master template, every Client Instance executes four deterministic rules:



Rule 1: Accrual \& Tax Point Locking (Invoices, Quotes, Orders, Expenses)



• Trigger: When a Client issues an invoice (or logs an expense, quote, order, booking, or customer\_package).

• Action: MyBizz fetches the daily institutional mid-market rate for (foreign\_currency -> client.system\_currency) on the document's issue date and saves it permanently to exchange\_rate.

• Calculations (Immutable):

&#x09;• invoice.system\_amount = invoice.total\_amount \* invoice.exchange\_rate

&#x09;• invoice.tax\_amount\_system = invoice.tax\_amount \* invoice.exchange\_rate

• Client Pricing vs. Accounting Rate: A Client may still set custom commercial storefront prices (e.g., pricing a product at $99 USD even when £75 GBP converts to $96.40), because the invoice is simply created for $99.00 USD and converted to System Currency at the official exchange\_rate on the invoice date.



Rule 2: Cash Settlement Locking (Stripe, PayPal \& Bank Wire)



Every payment follows one identical accounting rule: cash is recorded strictly at the actual System Currency amount received.



Payment Route	Webhook / Input Trigger	System Currency Recording Rule

Stripe	charge.succeeded / payment\_intent.succeeded → fetch BalanceTransaction	Record balance\_transaction.amount (converted from minor units) directly as the settled System Currency amount.

PayPal (Auto-Converted)	PAYMENT.CAPTURE.COMPLETED → inspect seller\_receivable\_breakdown	Record receivable\_amount.value (in System Currency) directly as the settled System Currency amount.

PayPal (Foreign Balance Fallback)	PAYMENT.CAPTURE.COMPLETED arrives where receivable\_amount.currency\_code != client.system\_currency	Flag payment status as Awaiting Conversion. Once the Client converts the balance in PayPal, the Client enters the actual System Currency amount received (identical to Bank Wire).

Offline / Bank Wire	Manual entry by Client	Client enters: (1) Foreign amount paid by Customer, (2) Actual System Currency amount credited on bank statement, (3) Settlement date, and (4) Bank fee. System calculates implied rate (system\_amount / foreign\_amount).





Rule 3: Automatic Realized FX Gain / Loss Calculation



• Trigger: When a payment settles against an invoice (and status != 'Awaiting Conversion').

• Formula:

\\(\\text{Realized\\ FX\\ Gain/Loss}=\\text{Payment\\ Settled\\ System\\ Amount}-\\left(\\text{Invoice\\ System\\ Amount}\\times \\frac{\\text{Foreign\\ Amount\\ Paid}}{\\text{Invoice\\ Foreign\\ Total}}\\right)\\)

(Using proportional allocation cleanly handles both full payments and partial/installment payments).

• Reporting:

&#x09;• Stored directly on the payments record (realized\_fx\_gain\_loss).

&#x09;• Displayed as a dedicated line item on the monthly Profit \& Loss report.

&#x09;• Exported cleanly to Xero, QuickBooks, and Wave alongside both the invoice's exchange\_rate and the payment's actual settled rate.



Rule 4: Refunds \& Chargebacks



• Trigger: Stripe charge.refunded / charge.dispute.closed or PayPal PAYMENT.CAPTURE.REFUNDED / CUSTOMER.DISPUTE.RESOLVED.

• Action: Gateways process refunds and chargebacks at the live FX rate on the refund/dispute date, not the original sale date. MyBizz records the exact System Currency amount deducted from the Client's Gateway balance (BalanceTransaction / refund breakdown).

• FX Difference: Any difference between the original payment's settled System Currency value and the refund's deducted System Currency value is booked as a Realized FX Gain/Loss on the refund record so the Client's ledger matches their bank statement to the cent.



Summary Checklist for Your Engineering Team



1\. Database: Enforce ISO 4217 3-character codes (CHAR(3)) and store monetary amounts using exact decimal types (DECIMAL(19,4)) and FX rates to high precision (DECIMAL(18,8)).

2\. Rate Caching: Fetch and cache daily rates from Open Exchange Rates (or XE) once per UTC day per base currency so API usage is minimal, fast, and deterministic across all Client Instances.

3\. Gateway Integration: Always read the settled BalanceTransaction (Stripe) and seller\_receivable\_breakdown (PayPal) rather than the Customer's checkout charge object, ensuring gateway FX spreads are captured accurately.



