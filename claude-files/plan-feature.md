---
title: "plan-feature"
description: Analyse and plan one feature of a Mybizz app (mb-3-cs, mb-1-fda, mb-4-ecom)
argument-hint: <slug> <feature name>
doc-id: "mb-cff98d10"
updated: "2026-11-30"
---
# Plan feature

Input: $ARGUMENTS  (first word = slug: `mb-3-cs`, `mb-1-fda` or `mb-4-ecom`; rest = feature)

## Sources (read all first)
1. `/mnt/c/dev/dev-{slug}/{slug}-project-library`: concept doc, architecture reference, schema, ADRs, specs, policies, `CONTEXT.md`.
2. `/mnt/c/dev/project-library-global`: specs, ADRs, `spec-nomenclature`, `anvil-docs`, `test-suite`.
3. The same feature in the other two apps. Keep it common across apps wherever possible.
4. `m3-custom-theme` component set for any UI.

## Analysis (Claude decides)
1. Purpose: what the feature does for which party (Mybizz party names only).
2. Fit: which app of the five (App 1–5), which tables, server functions, forms.
3. Rules check: not multi-tenant; nothing added to client instances; m3-custom-theme only; 2FA; page controls (tooltips toggle, help-video menu, dashboard link); five languages (English, French, German, Spanish, Italian); ASVS Level 2 principles.
4. Conflicts with existing documents: list each, with the fix.
5. Common parts shared with the other apps.

## Output
- **Feature summary** (max 5 bullets).
- **Build plan** (numbered, dependency order, PDLF step where it lands, Claude or David per step).
- **Documents to change** (table: repo, file, exact change).
- **Questions** (intent only, numbered, with recommendation).
- Write nothing until approved.
