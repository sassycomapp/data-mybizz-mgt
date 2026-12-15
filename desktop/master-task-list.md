---
title: "master-task-list"
doc-id: "mb-3052265b"
updated: "2026-12-15"
---
# Master Task List

The one task list of Mybizz. It holds only tasks that cannot be resolved at once. Every task states why it waits and what releases it. A task that can be resolved now is done now, never listed. A finished task is removed; its outcome lives in the canonical documents.

---

## mb-3-cs

1. **Amend the Clause Builder.** The approved design (2026-11-25) replaces the policy tables of Mybizz-CS (`privacy_policy`, `t_and_c`, `cookie_policy`) and Mybizz-Ecom (`returns_policy`, `delivery_policy`) with three tables.
   
   - **Design:**
     - `policies`: one row per policy (name, version, published date, page address, active).
     - `policy_clauses`: one row per clause of the client's policies (policy link, category, title, clause text, sort order, active, `feature_key` for cookie clauses tied to maps, video or payments).
     - `clause_library`: Mybizz's suggested clauses, read-only to the client, updated by Mybizz releases.
     - Every policy is shown in one display form (`PolicyPage`), one policy at a time. The client names a policy, then picks suggested clauses (each pick is copied into the client's policy) or writes its own. Every clause can be edited, switched off, reordered or deleted. Mybizz suggests; the client decides. Policies are optional.
     - Onboarding requires only the switch by which the client acknowledges responsibility for the business's policies. No policy has to be published before go-live. The footer and consent links show only published policies.
     - Publishing raises the policy's version and keeps a copy at `legal/{policy}/v{version}.html` in R2; consent records (kept 7 years) point to the version. Mybizz-Ecom's returns and delivery policies are seeded suggestions.
   - **Changes:**
     1. `project-library-global/docs-platform/authoritative-schema.md` sections 8.6 to 8.8 and mb-3-cs `schema-migration-log.md`: the three tables replace the Mybizz-CS policy tables.
     2. `authoritative-schema.md` sections 26.1 and 26.2 and `mb-4-ecom-schema-scope.md`: the same three tables, also replacing `returns_policy` and `delivery_policy`.
     3. `specifications-global/spec-legal-documents-and-consent.md` and `adr-global/adr-legal-policy-responsibility-acknowledgement-and-clause-builder-architecture.md`: the design above.
     4. The rule that policies are published before go-live is removed from the legal spec, `pol-common-aspects-for-mybizz-anvil-applications.md`, `test-suite/ts-conformance-checks.md`, ticket 40, `GLOSSARY.md` and both design documents.
     5. Screen requirements: `ClauseBuilder`, `PolicyEditorForm`; `PrivacyPolicyPage`, `TermsConditionsPage` and `CookiePolicyPage` become one `PolicyPage`; `FooterComponent` shows only published policies. `custom-component-requirements-matrix.md`, `DESIGN.md`, the SRS, ticket 12, `mb-3-cs-architecture-reference.md` and `adr-local/adr-schema-scope-reduction.md` follow the new tables.
   - **Why it waits:** a design change across three repositories that needs its own session. It is done before task 2 starts, because Step 12 reads these documents.
   - **Released by:** David opening the session for it.

2. **Re-run mb-3-cs from PDLF Step 12.** The Step 12 to 22 outputs predate the shared selling module ([[[default:adr-global/adr-shared-selling-module]]](C:/dev/project-library-global/adr-global/adr-shared-selling-module.md)), the Stripe design ([[[default:specifications-global/spec-stripe-payments-and-tax]]](C:/dev/project-library-global/specifications-global/spec-stripe-payments-and-tax.md)) and task 1. The run follows the re-run procedure of [[[pdlf:app-factory/phase-a-init/a01-reference|Step 1 Reference]]](C:/pdlf/app-factory/phase-a-init/a01-reference.md), section 6; Step 11 stands.
   
   - At the start, while `concept-locked` is reopened: business and marketing content moves out of `mb-3-cs-concept.md` (sections 3, 6, 9 and 12) to `C:\data-mybizz-mgt\business` or `C:\data-mybizz-mgt\marketing`.
   - After Step 22, before Step 23: the financial realignment. The pending entry of `schema-migration-log.md` (with task 1's tables) goes into `mb-3-cs-app1/anvil.yaml` through the `anvil-yaml` skill, then David's Resolve; the Step 19 ticket list and the flow diagrams for onboarding, settings, booking payment and cancellation, invoicing and credit notes, Stripe checkout and webhooks, and accounts export are refreshed; `DC-05`, `DC-10`, `DC-16` and `PR-01` are re-run; a new Step 22 receipt is written, with the ledger note in `docs-local\b16-financial-realignment.md`. The App 2 master template takes the local currencies, the three policy tables and the Mybizz Enterprise plan.
   - During the re-run, every document the re-run touches uses the glossary's terms: meeting type (never "delivery mode"), team member, Staff and user as `GLOSSARY.md` defines them, and broadcast (never "newsletter"). When the onboarding flow is redrawn, the flow-51 card's step-1 label ("Password / FIDO2 enrol") is corrected.
   - **Why it waits:** PDLF runs one step per session in the Projects-CS workspace, after task 1.
   - **Released by:** David starting `/pdlf-init` in Projects-CS.

## mb-1-fda, mb-2-subs, mb-4-ecom

1. **Enter each project into PDLF,** each in its own workspace (Projects-FDA, Projects-Ecom, Projects-Subs), by `/pdlf-init` at entry point 03 (`new-app-with-context`), because each project's concept already exists. None of the three has a PDLF run yet. Each project builds every global feature from its one design in `project-library-global`. For `mb-4-ecom`, Step 11 refiles its documents by the approved refile map and moves its Medusa material from `wip\` into `reference-platform-local\` (`source\`, `reference\`, `notes\`), which git and GBrain ignore, so Medusa stays outside the project's context, with David's permission.
   - **Why it waits:** David decides when each project starts; that is a business decision.
   - **Released by:** David starting the project's run.

## PDLF

1. **Rebuild Steps 17 to 46, one at a time, as the `mb-3-cs` run reaches each phase.** Each rebuilt step:
   
   - writes into the folders of the project template (`C:\dev\project-template\dev-(SLUG)\`) as each folder's `README.md` names them, by the [[[pdlf:pdlf-library/docs-local/app-factory-docs-update-method|App Factory Docs Update Method]]](C:/pdlf/pdlf-library/docs-local/app-factory-docs-update-method.md);
   - carries its own Canonical folders table ([[[pdlf:pdlf-library/policy-local/pol-memory-and-knowledge]]](C:/pdlf/pdlf-library/policy-local/pol-memory-and-knowledge.md));
   - checks each need against `skills-catalog.md` and [[[pdlf:pdlf-library/adr-local/skill-use-principle]]](C:/pdlf/pdlf-library/adr-local/skill-use-principle.md), with David approving any new skill;
   - is checked against the two Magnus919 security skills and the GBrain results it was scoped from, before its phase is proven.
   - At the end of Phase C, the trial of running a step's clean sections without a stop ([[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), item 5a) is judged: if a problem slipped through, item 5a returns to a stop after each section; if not, every step suite already run carries the same rule.
   - **Why it waits:** each step is rebuilt only when a real run reaches it.
   - **Released by:** the `mb-3-cs` run reaching each phase.

2. **Install the skills the `mb-3-cs` design needs:** `aws-ses` (AWS, `amazon-ses/skills`), `cloudflare` and `cf-cli` (Cloudflare, `cloudflare/skills`), and a translation skill written by Claude from `spec-translation.md`.
   
   - **Why it waits:** every install is David's decision.
   - **Released by:** David settling the install list.

3. **Prove the test suite and the governed memory pipeline on `mb-3-cs`.** At the first step that runs tests: PR-09 proves the local runtime (`ts_local.sh`, with the theme and routing served to the App Server), both Uplink connections, the `TEST_` users with second factors and the mail catcher; any test, template or tool that does not work as written is corrected. At the first real step: the governed memory pipeline is proven end to end.
   
   - **Why it waits:** both need a real step of the run.
   - **Released by:** the first steps of the `mb-3-cs` re-run.

4. **Secret scan at every commit.** `commit-all.sh` runs `gitleaks` on each repository before it commits, and stops that repository's commit when a secret is found.
   
   - **Why it waits:** `gitleaks` is not installed, and every install is David's decision.
   - **Released by:** David approving the install.

5. **Design the help and video documentation**, as one design job, before Phase E is built.
   
   - **Why it waits:** it needs David's design decisions, and Phase E is not yet reached.
   - **Released by:** the run reaching the end of Phase D.

6. **Phase E streamlining.** After the first three features run step by step, these are discussed with David, and only those he agrees are designed into PDLF: one run per feature (Steps 35 to 38A without a stop, except for a failing test after one fix attempt, the Anvil editor hand actions and the `build-verified` gate); one commit per feature; a low-cost model for code and tests with a stronger model for review, triage and stubborn failures; the tests and the gate always decide that a feature is done.
   
   - **Why it waits:** it needs three real features.
   - **Released by:** the third feature of Phase E.

7. **Anvil's `$app-testing` skill.** Anvil's `data-models` and `server-code` skills call it; it is assessed as a complement to the test suite's local runtime when Anvil publishes it.
   
   - **Why it waits:** Anvil has not published it in `anvil-agent-references`.
   - **Released by:** Anvil publishing it.

8. **Finish PDLF:** review PDLF as a whole; David backs up `C:\pdlf\` in full; the design of a step module, and how `pdlf-init` loads it, is settled with David; then every step's module is written from its proven suite and its build plan deleted.
   
   - The review includes the two open proving-run findings of Step 16 (`mb-3-cs-b16-app1-receipt.md`, "Proving-run findings" 1 and 2): no rule yet for a change David authorises after a later step's approval, and the architecture renderer has no README with a layout budget.
   - **Why it waits:** it needs `mb-3-cs` through every phase.
   - **Released by:** the end of the `mb-3-cs` run.

## OpenCode

1. **A Cupcake rule that blocks any OpenCode file write until the agent has run a GBrain search in that session**, in `~/.config/cupcake/policies/opencode/`, recorded in `mybizz-config-docs/cupcake/cupcake-config.md`. First confirm Cupcake can see earlier tool calls of the session; where it cannot, design the equivalent enforcement. Test: in the OpenCode web UI, a write before a GBrain search is blocked, and the same write after one succeeds.
   - **Why it waits:** it is built and tested inside OpenCode, with David running the test in the web UI.
   - **Released by:** David opening an OpenCode session for it.

## David's own actions

1. **In claude.ai, set each connector in use to ask for approval before acting** (Settings, Connectors, "Needs approval").
   - **Why it waits:** only David can change his claude.ai account settings.
2. **Amazon SES:** open Mybizz's AWS account and request SES production access.
   - **Why it waits:** only David can open the account.
3. **Cloudflare:** set up Mybizz's Cloudflare user, which clients invite with the roles Cloudflare R2 Admin and DNS.
   - **Why it waits:** only David can act in the account.
4. **Groq:** switch on Zero Data Retention (Settings, Data Controls) for Mybizz's Groq organisation (SR-53a).
   - **Why it waits:** only David can act in the account.
5. **Anvil:** in App 1's Users service of each project, "Require 2-factor authentication" is on; switch on "Allow 2-factor reset by email".
   - **Why it waits:** only David works in the Anvil editor.
6. **Easyship:** open a free Easyship account (no card) and read the four points of [[[default:docs-platform/mybizz-easyship-research|Mybizz Easyship Research]]](C:/dev/project-library-global/docs-platform/mybizz-easyship-research.md), section 3; Claude then adds them to its section 1. Before Phase E.
   - **Why it waits:** only David can open the account.
7. **PostgreSQL clean-up:** Windows has a duplicate `PostgreSQL` service, a `pgvector_user` role and leftover test databases; the WSL databases have never been listed in full. The ledger (`pdlf`, Windows, port 5433) and GBrain (`gbrain`, WSL, port 5432) are the only databases in use. Claude gives a read-only census of both servers, then the removals David approves.
   - **Why it waits:** removals on the database servers are David's to run.
8. **UK VAT:** register Mybizz-Live Ltd at incorporation, as an intending trader.
   - **Why it waits:** tied to incorporation.
9. **ICO:** register Mybizz-Live Ltd with the Information Commissioner's Office and pay its data protection fee, before launch.
   - **Why it waits:** tied to launch.
10. **Cyber Essentials:** when the certificate is issued (before 1 April 2027), Claude adds the statement and badge to the marketing website and to each business's client service agreement (`mb-3-cs-project-library\legal-local\client-service-agreement.md` and the template's copy), with the certificate number and expiry date.
    - **Why it waits:** the badge may be shown only once the certificate exists.
11. **Run the governance proof test again in each project workspace** (Projects-FDA, Projects-Subs, Projects-CS, Projects-Ecom), with that project's business folder in tests 5 and 7 ([[[mybizz-config-docs:claude-code/claude-code-reference]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-reference.md), "Governance proof test"). Every test must pass before the project's next PDLF run.
    - **Why it waits:** `~/.claude/settings.json` changed on 2026-12-15 (Windows programs allowed with approval, three folders added to the sandbox), and the test runs in a new session in each workspace.
    - **Released by:** David opening a new session in each project workspace.

## Mybizz-Live

1. **Bring the production of marketing material under management:** a maintained plan of what is produced, in which language, for which channel.
   - **Why it waits:** its scope is not yet set; David sets it.
   - **Released by:** David's scoping session.

## mb-5-mgmt

`mb-5-mgmt` is a separate project, scoped only once `mb-1-fda`, `mb-2-subs`, `mb-3-cs` and `mb-4-ecom` are built. Paddle applies to `mb-5-mgmt` only.

1. **Paddle:** open Mybizz's Paddle account and complete Paddle's approval; create the subscription product (£119 a month before tax, the annual price at 10 times the monthly price, assisted setup as a one-off price of one month's price), limited to Mybizz's markets ([[[default:specifications-global/spec-client-billing|Client Billing]]](C:/dev/project-library-global/specifications-global/spec-client-billing.md)); in Paddle's sandbox, one test checkout with a price override, recorded in Client Billing section 2; the accountant confirms how Paddle's reverse invoices go on the VAT return.
2. **Mybizz's own R2 bucket for App 5**, in Mybizz's Cloudflare account, which holds Paddle's billing notifications.
3. **Mybizz Enterprise:** `specifications-global/spec-client-instance-hosting.md` gains a section on the dedicated server: how App 5 sets it up, sizes it, releases to it, backs it up, rebuilds it, and runs the private test copy.
- **Why it waits:** `mb-5-mgmt` is scoped only after the four projects are built.
- **Released by:** the end of the four projects.
