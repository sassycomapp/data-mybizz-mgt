---
title: "MASTER PROMPT Mybizz Stripe Integration – Solution Architecture and PDLF Implementation"
doc-id: "mb-6539e6a7"
updated: "2026-12-10"
---
This the  **master implementation prompt** that instructs CLAUDE to act as a solution architect for Mybizz, translate the research into the PDLF documentation structure, and produce a coordinated implementation package for the developer and AI build agent.

The prompt seeks to prevent an important problem: allowing the researched information to become scattered across ADRs, specifications, policies and configuration documents without a single authoritative source.

Here is the prompt:

# MASTER PROMPT: Mybizz Stripe Integration – Solution Architecture and PDLF Implementation

## 1. ROLE AND OBJECTIVE

Act as a Senior Solution Architect, Business Analyst, Technical Documentation Architect and Anvil.works Integration Specialist.

Your task is to translate the supplied Stripe and Taxually research into a complete, coherent and implementation-ready solution for Mybizz.

You are not merely documenting research. You are designing how the researched information must be incorporated into the Mybizz application, its business rules, its configuration, its user interface, its operational policies and its development lifecycle.

The resulting solution must be suitable for implementation by a developer and an AI build agent working within the Mybizz Project Development Lifecycle Framework (PDLF).

You must think systematically, identify dependencies, resolve inconsistencies, identify outstanding decisions and produce documentation that collectively describes one consistent solution.

Do not start coding. First establish the architecture, decisions, specifications, policies and implementation requirements.

---

## 2. MYBIZZ APPLICATION CONTEXT

Mybizz is a business management platform for online businesses.

Terminology:

- **Mybizz:** The central application and platform.

- **Client:** A business using Mybizz.

- **Customer:** An individual or business purchasing products or services from a Mybizz Client.

- **Client Instance:** The individual Client's configured environment within the shared Mybizz application.

The application is developed using Anvil.works.

All Client instances operate on the same application architecture and dependencies. Therefore, the payment and tax architecture must be standardised across all Clients.

### Supported Client establishment zones

1. United States (US)

2. United Kingdom (UK)

3. European Union (EU)

4. Canada (CA)

### Payment and tax architecture

The intended architecture is:

- Stripe Payments is the exclusive payment provider.

- Stripe Tax Basic is the default tax calculation and collection solution.

- Stripe Tax Complete and its associated services are optional Client choices where additional tax compliance functionality is required.

- Taxually may provide additional tax registration or filing services through Stripe's Tax Complete offering.

- Mybizz must not introduce alternative payment providers or independent tax integrations without an explicitly approved architectural decision.

### Mybizz sales channels

Mybizz includes:

1. **Mybizz CS:** Customer service and related service transactions.

2. **Front Desk Assistant:** Service-related transactions.

3. **Mybizz Shop:** Physical product sales.

The tax treatment of services versus digital products must be investigated and explicitly resolved. Do not automatically assume that services are classified as digital products under Stripe's tax classification system.

---

## 3. THE RESEARCH AS THE STARTING POINT

Use the research supplied at the end of this prompt as the initial evidence base.

Important: The research is not a substitute for verified official documentation.

You must distinguish between:

- Confirmed facts.

- Research findings that still require verification.

- Architectural assumptions.

- Business decisions.

- Outstanding questions.

- Implementation recommendations.

Where possible, verify important technical and commercial details against current official Stripe, Taxually and Anvil.works documentation.

Do not invent API capabilities, subscription arrangements, prices, country coverage or integration features.

Where information is unavailable, explicitly identify the gap and its implications.

In particular, investigate:

- Stripe Connect and the appropriate account architecture for Mybizz Clients.

- Whether each Client requires an individual Stripe account.

- How Anvil.works' Stripe integration supports Client-specific payment processing.

- Whether Stripe-hosted onboarding or account registration is available through the integration.

- Whether onboarding can be initiated and accessed from the Mybizz settings page.

- Whether Stripe Tax Basic is enabled and configured per Stripe account.

- How Stripe Tax settings and tax registrations are managed.

- Whether Tax Complete requires a separate Client onboarding process.

- How physical goods and services must be classified for tax purposes.

Do not assume that Anvil's standard Stripe integration automatically supports Stripe Connect, multiple connected accounts or every required onboarding workflow.

---

## 4. REQUIRED SOLUTION DELIVERABLES

Produce the following deliverables as one coordinated documentation package.

### A. Architectural Decision Records (ADRs)

Create the necessary ADRs to formalise the architectural and business decisions.

At minimum, consider separate ADRs covering:

1. Exclusive use of Stripe as the payment provider.

2. Stripe account ownership and Client account architecture.

3. Stripe Payments integration architecture.

4. Stripe Tax Basic as the default tax solution.

5. Optional Stripe Tax Complete and Taxually services.

6. Supported Client establishment zones.

7. Customer destination and geographical restrictions.

8. Physical goods versus services tax classification.

9. Client-controlled payment and tax settings.

10. Stripe onboarding and account connection workflow.

Only create separate ADRs where there is a meaningful independent decision.

Each ADR must follow the Mybizz ADR format, or propose a consistent format if no existing template is available.

Each ADR must include:

- ADR identifier.

- Title.

- Status.

- Context.

- Problem statement.

- Decision drivers.

- Considered options.

- Decision.

- Rationale.

- Consequences.

- Dependencies.

- Security and compliance implications.

- Implementation implications.

- Related ADRs and specifications.

- Outstanding questions, if any.

Clearly distinguish decisions that are approved from those that remain proposed or require confirmation.

### B. Functional and Technical Specifications

Produce the specifications required to implement the solution.

At minimum, cover:

**1. Stripe account registration and connection**

- Client registration requirements.

- Stripe account creation and onboarding.

- Account connection and authorisation.

- Account status verification.

- Incomplete onboarding.

- Disconnection and reconnection.

- Error handling.

**2. Payment configuration**

- Stripe payment activation.

- Payment availability.

- Supported currencies.

- Payment transaction handling.

- Refunds and payment failures.

- Client-specific configuration.

- Webhooks and event handling.

**3. Tax configuration**

- Stripe Tax Basic activation and configuration.

- Tax calculation.

- Tax collection.

- Tax registrations.

- Tax settings.

- Tax codes and product classifications.

- Tax Complete and optional Taxually services.

- Tax coverage limitations.

**4. Geographical restrictions**

- Supported Client establishment zones.

- Customer destination restrictions.

- Payment availability versus tax calculation availability.

- Physical goods versus digital products and services.

- Countries where tax calculation is unavailable.

- Registration, filing and remittance limitations.

**5. Mybizz settings interface**  
Specify the controls, behaviour, validation and dependencies required on the Mybizz settings page.

Include:

- Stripe account connection status.

- Connect to Stripe action.

- Stripe account registration/onboarding access.

- Stripe Payments activation switch, if appropriate.

- Stripe Tax Basic activation or configuration.

- Tax Complete selection.

- Taxually registration or onboarding, where applicable.

- Relevant dropdown selections.

- Country and business establishment settings.

- Customer destination restrictions.

- Tax registration status.

- Configuration warnings.

- Links to Stripe account management.

For every switch and dropdown, define:

- Control name.

- Purpose.

- Data source.

- Default value.

- Available selections.

- Dependencies.

- Enable/disable conditions.

- Validation rules.

- Persistence requirements.

- User permissions.

- Resulting system behaviour.

- Error and warning states.

Do not create unnecessary switches for settings that should be controlled by Stripe or derived automatically from the Client's account status.

**6. Security and operational requirements**

- Stripe credentials and secret management.

- Client data isolation.

- Account ownership.

- Webhook verification.

- Permissions.

- Audit logging.

- Failure recovery.

- Configuration changes.

- Sensitive information handling.

### C. Policy Documents

Create the necessary Mybizz policies governing the use of Stripe.

These should define the non-negotiable platform rules and operational boundaries.

Consider:

- Approved payment provider policy.

- Stripe account ownership policy.

- Client eligibility policy.

- Payment activation policy.

- Tax configuration policy.

- Geographical selling restrictions.

- Tax registration responsibilities.

- Tax collection responsibilities.

- Tax filing and remittance responsibilities.

- Optional Tax Complete and Taxually services.

- Client responsibilities and liabilities.

Policies must be written as enforceable business rules, not merely descriptive explanations.

### D. Client Notices and Explainers

Create plain-language documents that explain the solution to Mybizz Clients.

The documents should explain:

1. Why Mybizz uses Stripe exclusively.

2. Why each Client must connect or register their own Stripe account.

3. How Stripe Payments works.

4. What Stripe Tax Basic provides.

5. What Stripe Tax Basic does not provide.

6. What Stripe Tax Complete offers.

7. The role of Taxually.

8. Additional charges and third-party agreements.

9. Countries in which Clients can sell.

10. Countries where tax calculation is supported.

11. Tax registration requirements.

12. Client responsibilities for tax compliance.

Avoid presenting tax calculation as equivalent to full tax compliance.

Make it clear where Clients must obtain independent tax advice or take additional action.

---

## 5. REQUIRED MYBIZZ TECHNICAL DOCUMENTATION

In addition to the ADRs, specifications, policies and Client notices, create or update the following four canonical documents.

These documents are particularly important because they are referenced by the Mybizz PDLF and used by developers and AI build agents.

### 5.1 stripe-config.md

**Purpose: Canonical configuration and settings.**

This document must contain the authoritative configuration definitions for the Stripe implementation.

Include:

- Approved architectural settings.

- Stripe account configuration.

- Client-specific configuration.

- Default values.

- Configuration flags.

- Switch definitions.

- Dropdown definitions.

- Allowed values.

- Dependencies.

- Country and zone definitions.

- Tax configuration.

- Payment configuration.

- Feature availability.

- Configuration validation rules.

- Environment-specific settings.

- Security requirements.

This must be the single source of truth for implementation configuration.

Do not duplicate conflicting configuration definitions elsewhere.

### 5.2 stripe-reference.md

**Purpose: Technical implementation reference.**

This document must tell the developer and AI build agent how, where, when and under what conditions the Stripe implementation works.

Include:

- Anvil.works integration references.

- Stripe API references.

- Stripe account architecture.

- Connect and onboarding workflows.

- Relevant API endpoints.

- Webhooks and events.

- Data structures.

- Database requirements.

- Backend functions.

- Frontend integration points.

- Settings page implementation references.

- Dependencies.

- Error handling.

- Security.

- Implementation sequences.

- External documentation links.

Clearly distinguish confirmed Anvil.works capabilities from functionality that must be developed separately.

### 5.3 stripe-explainer.md

**Purpose: Non-technical narrative explanation.**

Explain the entire solution in understandable language.

Cover:

- Why the architecture was selected.

- How the payment and tax solution works.

- Why Clients need their own Stripe accounts.

- How Mybizz interacts with Stripe.

- What the various tax services do.

- Why geographical restrictions exist.

- What Clients can and cannot do.

- Why particular configuration decisions were made.

This document must explain the rationale behind the architecture without requiring technical knowledge.

### 5.4 stripe-learnings.md

**Purpose: Canonical implementation learnings.**

This document records knowledge acquired during research, implementation, testing and troubleshooting.

Include:

- Confirmed technical discoveries.

- Anvil.works integration limitations.

- Stripe API behaviour.

- Tax service limitations.

- Unexpected behaviours.

- Resolved issues.

- Important implementation lessons.

- Verified workarounds.

- Outstanding technical uncertainties.

Clearly distinguish verified learnings from assumptions and hypotheses.

Do not allow temporary troubleshooting notes to become permanent architectural decisions without appropriate review.

---

## 6. MYBIZZ SETTINGS PAGE – CONFIGURATION DESIGN

Give particular attention to the Mybizz settings page.

The objective is to provide Clients with a straightforward interface for configuring their Stripe integration without exposing unnecessary technical complexity.

Design the proposed settings structure.

For example, consider the following logical sections:

**A. Stripe Account**

- Account connection status.

- Register/connect Stripe account.

- Complete onboarding.

- View Stripe account.

- Reconnect or resolve account issues.

**B. Payments**

- Stripe Payments status.

- Payment availability.

- Supported currencies.

- Relevant restrictions.

**C. Tax**

- Stripe Tax Basic status.

- Tax calculation settings.

- Tax Complete availability.

- Taxually onboarding, if applicable.

- Tax registration status.

**D. Selling Destinations**

- Supported customer destinations.

- Physical goods restrictions.

- Service and digital product restrictions.

- Tax calculation coverage.

These are proposed sections, not predetermined implementation decisions.

For every proposed control, explain whether it should be:

- A switch.

- A dropdown.

- A read-only status indicator.

- An action button.

- An informational notice.

- A link to an external Stripe-hosted page.

Avoid allowing the Client to manually enable functionality that Stripe has not authorised or that their account does not support.

The application must derive account status and capabilities from authoritative Stripe data wherever possible.

---

## 7. DATA AND CONFIGURATION ARCHITECTURE

Specify how Mybizz should store and manage Stripe-related information.

Consider:

- Client-to-Stripe-account relationships.

- Stripe account identifiers.

- Account connection status.

- Onboarding status.

- Payment configuration.

- Tax configuration.

- Tax registrations.

- Product tax classifications.

- Selling destination rules.

- Tax service selections.

- Configuration history.

- Audit records.

Clearly distinguish:

1. Mybizz-owned configuration.

2. Stripe-owned configuration.

3. Taxually-owned configuration.

4. Derived or calculated status information.

Specify which system is authoritative for each item.

Do not store sensitive Stripe credentials unnecessarily.

Identify database tables, fields, relationships and constraints that will be needed. Do not assume existing Mybizz database structures unless supplied.

---

## 8. IMPLEMENTATION SEQUENCING

Produce an implementation roadmap that respects technical dependencies.

The roadmap should include:

1. Architecture confirmation.

2. ADR approval.

3. Configuration design.

4. Stripe account architecture.

5. Anvil.works integration assessment.

6. Database design.

7. Backend implementation.

8. Stripe onboarding workflow.

9. Mybizz settings interface.

10. Payment processing.

11. Tax calculation and configuration.

12. Tax Complete and optional Taxually integration.

13. Geographical restrictions.

14. Testing.

15. Documentation finalisation.

16. Deployment and operational verification.

For every phase identify:

- Prerequisites.

- Deliverables.

- Dependencies.

- Acceptance criteria.

- Testing requirements.

- Related documents.

Identify which functionality can be implemented independently and which functionality must wait for architectural confirmation.

---

## 9. PDLF DOCUMENT GOVERNANCE

The documents must work together as one coordinated system.

Establish a documentation hierarchy and authority model.

The four canonical Stripe documents must have clearly defined responsibilities:

| Document            | Authority                              |
| ------------------- | -------------------------------------- |
| stripe-config.md    | Canonical configuration and settings   |
| stripe-reference.md | Technical implementation reference     |
| stripe-explainer.md | Business and architectural explanation |
| stripe-learnings.md | Verified implementation knowledge      |

ADRs must govern architectural decisions.

Specifications must define implementable requirements.

Policies must govern mandatory business rules.

Client notices must communicate the relevant rules and responsibilities.

Where documents refer to the same subject, they must reference the authoritative document rather than introduce competing definitions.

Define how changes to one document affect the others.

For example, changing an approved ADR may require updates to the specifications, stripe-config.md, stripe-reference.md and Client notices.

Include document identifiers, versioning, status, ownership and cross-references.

---

## 10. QUALITY CONTROL AND VALIDATION

Before finalising the solution, perform a consistency and completeness review.

Verify that:

- Every architectural decision has a corresponding implementation implication.

- Every implemented setting has a specification.

- Every switch and dropdown has defined behaviour.

- Every policy has an identifiable enforcement mechanism.

- Every Client-facing restriction has an appropriate explanation.

- All country restrictions are consistent.

- Payment availability is not confused with tax coverage.

- Tax calculation is not confused with tax registration or filing.

- Optional Tax Complete functionality is not presented as mandatory.

- Taxually is not represented as automatically included in Tax Basic.

- Client-specific Stripe accounts are not confused with Mybizz's own account.

- Anvil.works capabilities are verified rather than assumed.

- No conflicting or duplicated configuration sources exist.

Produce a traceability matrix linking:

**Research finding → ADR → Specification → Configuration → Policy → Client notice → Implementation task → Test case.**

Flag every missing link.

---

## 11. REQUIRED OUTPUT ORDER

Produce the solution in the following order:

1. Executive summary and proposed solution architecture.

2. Research verification and outstanding uncertainties.

3. Architectural decisions and ADRs.

4. Functional specifications.

5. Technical specifications.

6. Mybizz settings page design.

7. Data and configuration architecture.

8. Policies.

9. Client notices and explainers.

10. stripe-config.md.

11. stripe-reference.md.

12. stripe-explainer.md.

13. stripe-learnings.md.

14. Implementation roadmap.

15. Traceability matrix.

16. Outstanding decisions and risks.

Provide complete document contents, not merely document outlines.

Use separate, clearly identified Markdown documents that can be saved directly into the Mybizz documentation repository.

Do not combine unrelated documents into one large document.

---

## 12. WORKING METHOD AND IMPORTANT INSTRUCTIONS

Work methodically and do not prematurely finalise assumptions.

**First: Analyse.**

Review the research, identify what is known, what needs verification and what decisions must be made.

**Second: Architect.**

Establish the proposed end-to-end solution and identify the dependencies.

**Third: Decide.**

Produce proposed ADRs and identify decisions requiring approval.

**Fourth: Specify.**

Define the required application behaviour, settings, data structures and integrations.

**Fifth: Document.**

Produce the policies, Client notices and four canonical Stripe documents.

**Sixth: Validate.**

Check the complete documentation package for contradictions, omissions and implementation gaps.

If an important architectural decision cannot be made without additional information, ask a focused question rather than silently making an assumption.

Do not generate application code until the architecture and specifications are sufficiently mature.

The final result must be practical, precise and suitable for direct use by the Mybizz PDLF, its developers and its AI build agents.

---

# 13. RESEARCH INFORMATION

Use the following research as the initial evidence base:

[INSERT THE COMPLETE STRIPE AND TAXUALLY RESEARCHED INFORMATION HERE]

Do not omit the research findings or their limitations. Preserve the distinction between confirmed, unconfirmed and inferred information.

## **My recommendations before using this prompt**

There are four architectural matters I would pay particular attention to.

**1. Stripe account architecture is the first major decision.**

Do not  assume that each Client simply connects an ordinary Stripe account through Anvil's standard integration. Investigate whether the intended architecture requires Stripe Connect, direct Stripe account connections, or another supported arrangement.

This decision affects almost everything else.

**2. Separate mandatory platform settings from optional Client settings.**

For example:

| Setting                   | Recommended treatment                            |
| ------------------------- | ------------------------------------------------ |
| Payment provider          | Fixed: Stripe                                    |
| Stripe account connection | Client action                                    |
| Stripe Tax Basic          | Default tax solution                             |
| Tax Complete              | Optional Client choice                           |
| Taxually services         | Subject to eligibility and separate terms        |
| Selling destinations      | Controlled by verified capabilities and policies |

**3. Make** `stripe-config.md` **authoritative.**

The AI build agent should never have to guess whether a switch defaults to ON or OFF, whether a dropdown allows a particular selection, or whether a feature is available in a particular zone.

**4. Keep research verification separate from architectural approval.**

A research finding should not automatically become an approved ADR. For example, the fact that Stripe supports a particular country does not automatically mean Mybizz should permit every Client to sell there.

## **One additional recommendation**

I would implement this as a two-stage exercise:

- **Stage 1 – Architecture and documentation:** Generate and review the ADRs, specifications, policies and four canonical documents.

- **Stage 2 – PDLF implementation:** Once the architecture is approved, instruct the AI build agent to implement the solution using those documents as its authoritative references.

This prevents the AI from prematurely building a settings page around an account architecture that may subsequently change.

**My strongest recommendation:** Treat the Stripe account architecture and the Anvil.works integration assessment as mandatory approval gates before authorising development. 
