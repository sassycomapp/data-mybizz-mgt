---
title: "master-task-list"
doc-id: "mb-3052265b"
updated: "2026-12-10"
---
# Master Task List — mybizz-OS

Open tasks for mybizz-OS-level work, in preferred execution order.
PDLF-specific work lives on [[[pdlf:pdlf-library/docs-local/pdlf-todo|Active PDLF To-Do List]]](C:/pdlf/pdlf-library/docs-local/pdlf-todo.md);
deferred matters on Deferred and Unresolved Matters. Completed items
are reviewed below the line, then migrated to canonical docs and removed.

---

# Task list


## mb-3-cs

1. Re-open Mybizz CS design steps b12 to b16 for the shared selling module and the Stripe design. The selling module (catalogue, stock, orders including counter sales, collection, downloads) is now part of Mybizz CS ([[[default:adr-global/adr-shared-selling-module]]](C:/dev/project-library-global/adr-global/adr-shared-selling-module.md)), and Stripe follows [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md), [[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md) and [[[default:specifications-global/spec-stripe-payments-and-tax]]](C:/dev/project-library-global/specifications-global/spec-stripe-payments-and-tax.md). The b12 to b16 PDLF outputs predate both.

## project-library-global

1. Write the missing ADR `adr-common-and-trade-modules`. Nine Mybizz CS documents cite it (among them `design/app1/design-doc.md` and `adr-local/adr-common-feature-reads-trade-data.md`), but the ADR exists nowhere. Its rule, as the Mybizz CS design doc records it: the trade part may use the common part; the common part never uses the trade part; no common table links to a trade table.
