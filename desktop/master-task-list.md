---
title: "master-task-list"
doc-id: "mb-3052265b"
updated: "2026-12-26"
type: record
aliases: ["mb-3052265b"]
---
# Master Task List

The one list of Mybizz tasks that have no other home: David's own actions, account work, and cross-cutting fixes outside any project library. A project's planned work lives in its project library's `planned-work` folder, one file per task. Every task here states why it waits and what releases it. A task that can be resolved now is done now, never listed. A finished task is removed; its outcome lives in the canonical documents.

---

## mybizz-scripts

1. **Secret scan at every commit.** `commit-all.sh` runs `gitleaks` on each repository before it commits, and stops that repository's commit when a secret is found.
   
   - **Why it waits:** `gitleaks` is not installed, and every install is David's decision.
   - **Released by:** David approving the install.

## OpenCode

1. **A Cupcake rule that blocks any OpenCode file write until the agent has run a GBrain search in that session**, in `~/.config/cupcake/policies/opencode/`, recorded in `mybizz-config-docs/cupcake/cupcake-config.md`. First confirm Cupcake can see earlier tool calls of the session; where it cannot, design the equivalent enforcement. Test: in the OpenCode web UI, a write before a GBrain search is blocked, and the same write after one succeeds.
   - **Why it waits:** it is built and tested inside OpenCode, with David running the test in the web UI.
   - **Released by:** David opening an OpenCode session for it.

## David's own actions

1. **In claude.ai, set each connector in use to ask for approval before acting** (Settings, Connectors, "Needs approval").
   - **Why it waits:** only David can change his claude.ai account settings.
2. **Amazon SES:** open Mybizz's AWS account, set SES pricing to à la carte (not the default Essentials plan) and request SES production access.
   - **Why it waits:** only David can open the account.
3. **Cloudflare:** set up Mybizz's Cloudflare user, which clients invite with the roles Cloudflare R2 Admin and DNS.
   - **Why it waits:** only David can act in the account.
4. **Groq:** switch on Zero Data Retention (Settings, Data Controls) for Mybizz's Groq organisation (SR-53a).
   - **Why it waits:** only David can act in the account.
5. **Anvil:** in App 1's Users service of each project, "Require 2-factor authentication" is on; switch on "Allow 2-factor reset by email".
   - **Why it waits:** only David works in the Anvil editor.
6. **Easyship:** open a free Easyship account (no card) and read the four points of [[[default:shared-features/shared-f-042/research|Mybizz Easyship Research]]](C:/dev/project-library-global/shared-features/shared-f-042/research.md), section 3; Claude then adds them to its section 1. Before Phase E.
   - **Why it waits:** only David can open the account.
7. **PostgreSQL clean-up:** Windows has a duplicate `PostgreSQL` service, a `pgvector_user` role and leftover test databases; the WSL databases have never been listed in full. The ledger (`pdlf`, Windows, port 5433) and GBrain (`gbrain`, WSL, port 5432) are the only databases in use. Claude gives a read-only census of both servers, then the removals David approves.
   - **Why it waits:** removals on the database servers are David's to run.
8. **UK VAT:** register Mybizz-Live Ltd at incorporation, as an intending trader.
   - **Why it waits:** tied to incorporation.
9. **ICO:** register Mybizz-Live Ltd with the Information Commissioner's Office and pay its data protection fee, before launch.
   - **Why it waits:** tied to launch.
10. **Cyber Essentials:** when the certificate is issued (obtained from the first client income), Claude adds the statement and badge to the marketing website and to each business's client service agreement (`C:\data-mybizz-mgt\business\mybizz-cs\client-service-agreement.md`), with the certificate number and expiry date.
    - **Why it waits:** the badge may be shown only once the certificate exists.
11. **Run the governance proof test again in each project workspace** (Projects-FDA, Projects-Subs, Projects-CS, Projects-Ecom), with that project's business folder in tests 5 and 7 ([[[mybizz-config-docs:claude-code/claude-code-reference]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-reference.md), "Governance proof test"). Every test must pass before the project's next PDLF run.
    - **Why it waits:** `~/.claude/settings.json` changed on 2026-12-15 (Windows programs allowed with approval, three folders added to the sandbox), and the test runs in a new session in each workspace.
    - **Released by:** David opening a new session in each project workspace.
12. **Google Cloud:** create Mybizz's Google Cloud project and OAuth client for calendar connection (f-031 specification 1.8 step 1), with the redirect `https://mgmt.mybizz.live/_/api/google/callback`, and submit the app for Google's verification for `calendar.freebusy` and `calendar.app.created`. Without verification, users see an unverified-app warning and the app is limited to 100 users; verification is a go-live prerequisite.
    - **Why it waits:** Google's consent screen must link a Mybizz privacy notice that describes the Google Calendar data used, so `mybizz.live/privacy.html` gains that section first; only David can create the Google Cloud project.
    - **Released by:** the privacy notice section published, then Google approving the verification.
13. **Provider account checks:** Claude runs the checks in section 3 of the `research.md` of each shared feature, for Amazon, Cloudflare, Stripe, Paddle, OpenRouter, Groq, Google, Meta, SMSGate and the Facebook and LinkedIn share windows.
    - **Why it waits:** the provider accounts are not set up.
    - **Released by:** David opening each account.
14. **Paddle prices in other currencies:** set the fixed price of each product in each market currency (US dollars, Canadian dollars and euros where that product is sold).
    - **Why it waits:** the Paddle account is not set up; the figures are David's.
    - **Released by:** David opening the Paddle account and settling the figures.
15. **Help video address:** create Mybizz's Cloudflare R2 media bucket, published at `media.mybizz.live` with no cookie-setting Cloudflare feature (f-006 specification); Claude then reads the address's cookies.
    - **Why it waits:** no help video exists yet; only David can act in the account.
    - **Released by:** the first help video being ready to publish.
16. **Cloudflare: remove the two old management addresses.** Steps, in the Cloudflare website:
    1. Sign in and open the domain `mybizz.live`.
    2. Open DNS, then Records.
    3. On the row named `mb-3-cs-app5`, choose Edit, then Delete, and confirm.
    4. On the row named `mb-4-ecom-app5`, choose Edit, then Delete, and confirm.
    5. Tell Claude. Claude then takes the two addresses out of `web-and-email-config.md` and `web-and-email-explainer.md`.
    - **To put one back:** add a record of type A, the same name, content `52.56.203.177`, Proxied.
    - **Why it waits:** only David can act in the account.

## Mybizz-Live

1. **Bring the production of marketing material under management:** a maintained plan of what is produced, in which language, for which channel.
   - **Why it waits:** its scope is not yet set; David sets it.
   - **Released by:** David's scoping session.
2. **Per-client cost tables in the Mybizz-Subs and Mybizz-Ecom business plans**, including AI and voice (Groq, and Amazon Polly for spoken answers and briefings), costed as in the Mybizz-CS business plan section 2.
   - **Why it waits:** neither plan has a per-client cost table yet; costs and margins are David's business figures.
   - **Released by:** David settling those plans' cost tables.
3. **Public security page on mybizz.live:** test results from Mozilla HTTP Observatory and SSL Labs, the public wording of `ts-method.md` section 1, and suppliers' certificates labelled as the suppliers'.
   - **Why it waits:** the website is not live.
   - **Released by:** the website going live.
