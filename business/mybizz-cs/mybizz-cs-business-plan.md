---
title: "mybizz-cs-business-plan"
doc-id: "mb-a926628b"
updated: "2026-12-28"
type: business
tags: ["business"]
aliases: ["mb-a926628b"]
---
# Mybizz-CS — Business Plan

The revenue, the cost per client, the market timing, the competitive positioning, the success metrics and the risks of Mybizz-CS. The product and its prices are in [[[mb-3-cs-project-library:docs-local/mb-3-cs-concept]]](C:/dev/dev-mb-3-cs/mb-3-cs-project-library/docs-local/mb-3-cs-concept.md) section 9. All amounts are GBP and exclude VAT. Mybizz-Live Ltd's fixed costs and the monthly forecast are in `mybizz-live-budget.xlsx` (sheet Forecast B), in `C:\data-mybizz-mgt\business\mybizz-live`, which is the single source of every figure here.

---

## 1. Cash Flow

- Every client pays in advance, for the month or the year ahead.
- Hetzner, Ubicloud, Amazon Web Services (SES and Polly) and Groq charge Mybizz after use, on one bill at the end of each month.
- Each client's payment therefore reaches Mybizz before that client's costs fall due.

## 2. Per Client

| Per client, per month, at £119 | GBP |
|---|---|
| Subscription, before tax | £119.00 |
| Paddle's fee (5% + £0.38) | −£6.33 |
| Paid out to Mybizz | £112.67 |
| Amazon SES: email sent and received | −£1.00 |
| Groq: voice £0.25 and AI writing £0.50 | −£0.75 |
| Amazon Polly: spoken answers and briefings | −£5.76 |
| Hetzner: application servers, at 45 clients | −£6.22 |
| Left toward the shared database and Mybizz-Live Ltd's fixed costs | £98.94 |

- An annual-plan client pays £1,190 once a year, less Paddle's fee of £59.88, and leaves £94.18 a month before costs.
- **Amazon SES at £1.00:** 2 broadcasts to 2,000 contacts, 1,000 business emails sent and 1,000 emails received each month, with room for almost double that volume.
- **Groq voice at £0.25:** 5 team members giving 20 voice commands a day on 22 working days, each billed at Groq's 10-second minimum.
- **Amazon Polly at £5.76:** the same 2,200 voice answers a month at about 200 characters each (440,000 characters, £5.24), and one morning briefing of about 400 characters for each of 5 team members on 22 working days (44,000 characters, £0.52), at $16 per million characters.

## 3. Hosting

- **Database:** the Ubicloud database service with its standby, £116.22 a month, shared with Mybizz-FDA and counted once in the budget.
- **Application server:** a Hetzner `CPX42` with backups and its IPv4 address, £69.96 a month. One server holds 12 client copies.
- **Always-running copy:** 1, the test copy, from Month 5, before the first clients. The two demo apps run on the Anvil Business account.
- **Heavy clients:** a client raised from 1 GB to 2 GB of memory takes 2 places on a server, so every 12 heavy clients add one more server at £69.96 a month.
- The hosting design is [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md).

## 4. Why Now

- **Digital service businesses are normal.** The share of service businesses operating online rose sharply after 2020 and has not fallen back.
- **AI is expected.** Small business owners are looking for AI-powered tools, and Mybizz-CS includes AI and voice in the price.
- **Marketplace fatigue.** A growing group of service businesses want to own their customer relationships instead of paying commissions to a marketplace.

## 5. Competitive Positioning

### 5.1 Where Mybizz-CS sits

The market has three segments:

- **Marketplace platforms** (Booksy, Vagaro, Mindbody, Fresha): discovery first. The business appears among its competitors, pays commissions, competes for visibility and does not own its customer relationships.
- **Single-purpose tools** (Calendly, Acuity, Square Appointments, Wave, Mailchimp): each does one thing well; together they create the fragmentation problem.
- **Enterprise software** (Salesforce, HubSpot's higher tiers): built for companies with operations teams and large budgets; unsuited to a solo practitioner or small team.

Mybizz-CS fills the gap between them: a complete, integrated operating system at a price a solo practitioner or small team can afford, with full data ownership and no marketplace.

### 5.2 The real cost comparison

Mybizz-CS replaces a set of separate tools. The fair comparison is the full set of tools a business needs to match what Mybizz-CS includes.

**A team of six, separate tools (list prices, 2026):** an owner, a manager, an administrator, one practitioner and two salespeople. Prices listed in US dollars are shown in GBP at Mybizz's planning rate of $1 = £0.745.

| Need | Typical tool | Per month |
|---|---|---|
| Website, hosting, security certificate, blog | Squarespace Core (annual billing) | £17 |
| Online booking with reminders, intake forms and payment at booking | Acuity Scheduling Standard (up to 6 calendars) | £25 |
| CRM, sales pipeline and email marketing | HubSpot Starter Customer Platform, 6 seats at about £15 | £89 |
| Invoicing and time tracking | FreshBooks Lite, plus 5 team members at about £8 | £58 |
| AI writing assistant | Jasper Pro, 1 seat | £51 |
| **Total** | | **£240** |

That total does not include a team email inbox, voice access, backups, legal pages, reviews, a customer portal, accounts, or the cost of having it all set up, and every further team member adds more per-seat fees.

**All-in-one platforms, for the same team of six:**

| | HoneyBook Premium | GoHighLevel Starter | **Mybizz-CS** |
|---|---|---|---|
| Price per month | £96, plus a website at £17 | £72, plus £72 for unlimited AI | **£119** |
| Same price at any team size | no — 10 people maximum | yes | **yes** |
| No Mybizz fee on payments; Stripe's own fees only | no — 2.9% + about £0.19 through HoneyBook | — | **yes** |
| No usage billing (SMS, calls, AI) | — | no — billed per use | **yes** |
| Voice assistant and spoken morning briefing | no | no | **yes** |
| Backups in the client's own storage | no | no | **yes** |
| Leave at any time with all data and backups | — | — | **yes** |
| Month-to-month plan, no contract | — | — | **yes** |
| Support straight from the founder | no | no | **yes** |

**Booking platforms with a marketplace:**

| | Booksy | Vagaro | Mindbody | **Mybizz-CS** |
|---|---|---|---|---|
| Base price | about £22/mo | about £22/mo | £74–£521/mo | **£119/mo** |
| Per-team-member fee | +£15/person | +£7/calendar | included | **included** |
| Processing fee | 2.49–2.69% | 2.2–3.5% | 3.5% | **gateway rate only** |
| Marketplace commission | up to £37/mo (Boost) | none | 20% new customer | **none** |
| Add-ons required | none listed | forms, SMS, storage | many | **none** |
| Website included | no | add-on | no | **yes** |
| CRM, team inbox, email marketing, invoicing, accounts, blog included | no | partly, with add-ons | partly | **yes** |
| AI assistance and voice included | no | no | no | **yes** |
| Hosting included | no | no | no | **yes** |
| Client owns data | no | no | no | **yes** |
| Competitors on the business's page | yes | yes | yes | **no** |

Mybizz-CS costs less than half of the separate tools it replaces for a team of six, and the gap grows with every team member, because Mybizz-CS charges no per-team-member fee.

### 5.3 The ownership argument

On any marketplace platform, the business's customers are the platform's customers. The platform's algorithm decides the business's visibility. Competitors appear next to the business's listing. If a business builds its customer base through Booksy and then leaves, the customers remain in Booksy's ecosystem.

On Mybizz-CS, the client's customer database is structurally isolated. It exists only in the client's application instance. No other business can access it. No algorithm affects the client's visibility. The client's customers are the client's customers on day one and remain the client's permanently.

Every client's data is also backed up to the client's own Cloudflare R2 bucket, and can be exported as CSV at any time. There is no lock-in: the monthly plan runs month to month, and the client can take the client's data, emails and backups and leave at any time.

### 5.4 The simplicity advantage

Marketplace platforms do one thing: booking and discovery. Businesses using them still set up and pay for a website, a blog, landing pages, a CRM, email addresses and an inbox, email marketing, invoicing and accounts separately. Mybizz-CS replaces all of those tools — all in one platform, all working together, all included in the price.

## 6. Success Metrics

| Metric | Target |
|---|---|
| First clients onboarded | 10 |
| Total clients at capacity | 100 |
| Annual recurring revenue at capacity | £94,800 |
| Client retention (year 1 to year 2) | >90% |
| Average onboarding-to-live time | <7 days |
| Support tickets per client per month | <2 |

## 7. Risks and How Mybizz-CS Answers Them

**Founder capacity.** Every support ticket lands with the founder; at 100 clients, three tickets per client per month is 300 tickets. Mybizz-CS answers with self-service help on every screen (f-006), built before launch, a support target of under two tickets per client per month, and at-risk alerts (f-012) that show where attention is needed first.

**Early churn.** A client who does not see value in the first weeks leaves quietly. Mybizz-CS answers with the at-risk alerts (f-012), a streamlined self-serving setup with a help video on every step (f-003), sample data that shows every report working from the first day (concept section 8), and the demo apps that show the product before the client pays (f-014).

**Competitors copying.** Features can be copied. Mybizz-CS's defence is what cannot be copied easily: founder-direct support, one price for the whole team in each market's own currency, and an ownership architecture that marketplace platforms cannot offer.

**Cost per client.** Hosting, AI and voice have a real cost per client. The Mybizz management app records each client's hosting, email and AI usage (f-011, f-012), each client has its own container and database, and the cost per client is reviewed every month.

**A problem with no name.** Business owners feel overwhelmed by tools and costs, but do not name the problem. Mybizz-CS marketing names the problem — the five-tool problem — before it sells the features.

## Links

- **Governs:** [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (hosting behind the cost per client).
- **Uses:** [[[data-mybizz-mgt:business/mybizz-live/mybizz-live-business-plan]]](C:/data-mybizz-mgt/business/mybizz-live/mybizz-live-business-plan.md) (the company plan); [[[data-mybizz-mgt:marketing/mybizz-live-marketing-plan]]](C:/data-mybizz-mgt/marketing/mybizz-live-marketing-plan.md) (marketing).
- **Topics:** business.
