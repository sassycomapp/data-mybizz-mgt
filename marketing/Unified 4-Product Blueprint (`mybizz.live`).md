---
title: "Unified 4-Product Blueprint (`mybizz.live`)"
doc-id: "mb-4e0e4296"
updated: "2026-12-24"
---
## Unified 4-Product Blueprint (`mybizz.live`)

All four products follow the exact same DNS, routing, page, micro-tool, tracking, and launch rules.

### 1. Identical Domain & Routing Pattern

| **Product**              | **Marketing & Micro-Tool**             | **App (Tenant Env)**            |
| ------------------------ | -------------------------------------- | ------------------------------- |
| **MyBizz Front Desk**    | `frontdesk.mybizz.live` (`/tools`)     | `app.frontdesk.mybizz.live`     |
| **MyBizz Subscriptions** | `subscriptions.mybizz.live` (`/tools`) | `app.subscriptions.mybizz.live` |
| **MyBizz Services**      | `services.mybizz.live` (`/tools`)      | `app.services.mybizz.live`      |
| **MyBizz Shop**          | `shop.mybizz.live` (`/tools`)          | `app.shop.mybizz.live`          |

- **SSL/DNS:** Wildcard TLS on `*.mybizz.live` plus explicit `app.<product>.mybizz.live` records (or `*.<product>.mybizz.live` certs) across all four.

- **Shared chrome:** Identical branding, legal pages, and cross-product footer links.

### 2. Identical 4-Page Skeleton & Matching Micro-Tools

Every product ships the same four routes:

1. `/` — Value prop, 3-step workflow, tier preview, primary CTA.

2. `/tools` — One interactive calculator/estimator outputting a score or estimate + app CTA.

3. `/compare` — Side-by-side build vs. buy / spreadsheet vs. single-tenant breakdown.

4. `/start` — Lead capture / onboarding handoff with UTM tags (`?utm_source=tool&utm_product=<slug>`).

Matching micro-tools:

- **Front Desk:** Missed-enquiry & no-show revenue loss calculator.

- **Subscriptions:** Churn & failed-renewal leakage calculator.

- **Services:** Billable utilization & scope-creep margin calculator.

- **Shop:** Net margin & checkout-drop recovery calculator.

### 3. Identical Tracking, Repos & Rollout Rules

- **Attribution:** One UTM schema (`product`, `tool`, `campaign`) feeding the same CRM/signup table; no Twilio numbers required for software lead-gen.

- **Repos & CI/CD:** One template repo per product (`mybizz-fda`, `mybizz-subs`, `mybizz-cs`, `mybizz-ecom`) with identical headers and sitemap generation.

- **Phased activation:** Deploy all four skeletons with the same structure, publish `frontdesk.mybizz.live` first, keep the other three `noindex` (or dark) until Front Desk hits your revenue threshold, then lift `noindex` in one batch.

## Unified 4-Product Micro-Tool & CTA Spec (`mybizz.live`)

All four products use the exact same calculator layout, UX flow, UTM attribution contract, and handoff to `app.<product>.mybizz.live`.

### 1. Identical Tool UX & Page Flow (`/tools` → `/start`)

- **Inputs (4 numeric fields + 1 optional unit toggle):**
  
  1. Monthly volume (enquiries / active subscribers / billable hours / orders)
  
  2. Average revenue per unit (booking value / ARPU / hourly rate / AOV)
  
  3. Current leakage rate % (missed/no-shows / churn+failed renewals / unbilled+scope creep / cart abandonment)
  
  4. Target recovery % (default `25%`, adjustable `10–50%`)

- **Outputs (3 cards):**
  
  1. Estimated monthly revenue currently leaking
  
  2. Projected monthly revenue recovered
  
  3. Estimated payback vs. software cost

- **Primary CTA:** `Start [Product Name]` → `https://app.<product>.mybizz.live/signup?utm_source=tool&utm_medium=organic&utm_campaign=<slug>&utm_content=tools_v1`

- **Secondary CTA:** `Compare setups` → `https://<product>.mybizz.live/compare`

### 2. Per-Product Formulas & Copy

| **Product**                                            | **Tool Title**                        | **Leakage Formula (Monthly)**           | **Headline Result Copy**                            | **CTA Label**       |
| ------------------------------------------------------ | ------------------------------------- | --------------------------------------- | --------------------------------------------------- | ------------------- |
| **MyBizz Front Desk** (`frontdesk.mybizz.live`)        | Missed-Enquiry & No-Show Calculator   | `enquiries * avg_booking * leakage_pct` | "You're leaving **$X/mo** on the front desk floor." | Start Front Desk    |
| **MyBizz Subscriptions** (`subscriptions.mybizz.live`) | Churn & Failed-Renewal Calculator     | `subscribers * arpu * leakage_pct`      | "Failed renewals & churn cost **$X/mo**."           | Start Subscriptions |
| **MyBizz Services** (`services.mybizz.live`)           | Utilization & Scope-Creep Calculator  | `hours * hourly_rate * leakage_pct`     | "Unbilled & over-scoped work drains **$X/mo**."     | Start Services      |
| **MyBizz Shop** (`shop.mybizz.live`)                   | Margin & Checkout-Recovery Calculator | `orders * aov * leakage_pct`            | "Abandoned checkouts & margin drag cost **$X/mo**." | Start Shop          |

### 3. Shared Rollout & Tracking Rules

- **Capture fields on `/start`:** `email`, `company`, `utm_source`, `utm_medium`, `utm_campaign`, `utm_content`, `tool_estimate_monthly`.

- **Parity rule:** Ship the same `/tools` component across all four template repos (`mybizz-fda`, `mybizz-subs`, `mybizz-cs`, `mybizz-ecom`), keep `frontdesk.mybizz.live` indexed first, and hold the other three `noindex` until the Front Desk revenue gate passes.



## Unified MyBizz Game Plan (Adapted from the Video Audit)

Based on the audit in [this video](http://www.youtube.com/watch?v=jidVpPtESLQ)—keep the "prove one cell first" discipline [[01:08Opens in a new window](https://www.youtube.com/watch?v=jidVpPtESLQ&t=68)], [[05:38Opens in a new window](https://www.youtube.com/watch?v=jidVpPtESLQ&t=338)], avoid doorway/scaled-content spam [[02:23Opens in a new window](https://www.youtube.com/watch?v=jidVpPtESLQ&t=143)], [[05:24Opens in a new window](https://www.youtube.com/watch?v=jidVpPtESLQ&t=324)], and skip per-site Twilio/domain bloat [[01:28Opens in a new window](https://www.youtube.com/watch?v=jidVpPtESLQ&t=88)], [[01:51Opens in a new window](https://www.youtube.com/watch?v=jidVpPtESLQ&t=111)]—here is your single, consistent game plan across all four products.

### 1. Identical Architecture (No Exceptions)

| **Product**              | **Marketing Hub**           | **Micro-Tool** | **App (Tenant Env)**            | **Repo Template** |
| ------------------------ | --------------------------- | -------------- | ------------------------------- | ----------------- |
| **MyBizz Front Desk**    | `frontdesk.mybizz.live`     | `/tools`       | `app.frontdesk.mybizz.live`     | `mybizz-fda`      |
| **MyBizz Subscriptions** | `subscriptions.mybizz.live` | `/tools`       | `app.subscriptions.mybizz.live` | `mybizz-subs`     |
| **MyBizz Services**      | `services.mybizz.live`      | `/tools`       | `app.services.mybizz.live`      | `mybizz-cs`       |
| **MyBizz Shop**          | `shop.mybizz.live`          | `/tools`       | `app.shop.mybizz.live`          | `mybizz-ecom`     |

- **SSL/DNS:** Wildcard/matching TLS across `*.mybizz.live` and `app.<product>.mybizz.live` (no separate per-site phone numbers; use UTM tracking instead).

- **Shared 4-page skeleton:** `/` (value prop + workflow), `/tools` (interactive calculator), `/compare` (build vs. buy / spreadsheet vs. single-tenant), `/start` (lead capture with UTM handoff).

### 2. Identical Micro-Tool Spec (`/tools` → `/start`)

- **4 numeric inputs + optional unit toggle:** monthly volume, revenue per unit, leakage %, target recovery % (default `25%`).

- **3 output cards:** monthly leaking revenue, projected monthly recovered revenue, payback vs. software cost.

- **UTM handoff:** `https://app.<product>.mybizz.live/signup?utm_source=tool&utm_medium=organic&utm_campaign=<slug>&utm_content=tools_v1`.

| **Product**       | **Calculator**             | **Formula (Monthly)**                   | **Headline Result**                                 |
| ----------------- | -------------------------- | --------------------------------------- | --------------------------------------------------- |
| **Front Desk**    | Missed-Enquiry & No-Show   | `enquiries * avg_booking * leakage_pct` | "You're leaving **$X/mo** on the front desk floor." |
| **Subscriptions** | Churn & Failed-Renewal     | `subscribers * arpu * leakage_pct`      | "Failed renewals & churn cost **$X/mo**."           |
| **Services**      | Utilization & Scope-Creep  | `hours * hourly_rate * leakage_pct`     | "Unbilled & over-scoped work drains **$X/mo**."     |
| **Shop**          | Margin & Checkout-Recovery | `orders * aov * leakage_pct`            | "Abandoned checkouts & margin drag cost **$X/mo**." |

### 3. Execution & Rollout Sequence

1. **Scaffold identically:** Build the four repos from one shared template so `/tools`, `/start`, headers, sitemaps, and legal pages are identical.

2. **Prove Cell #1 (Front Desk):** Index and drive traffic only to `frontdesk.mybizz.live`; keep `subscriptions`, `services`, and `shop` `noindex` (or dark) behind the exact same build pipeline.

3. **Revenue gate:** Verify real signups/paying tenants on `app.frontdesk.mybizz.live` before lifting `noindex` on the other three.

4. **Batch unlock:** Once the gate passes, enable indexing on the remaining three marketing hubs simultaneously using the same UTM and CRM table.
