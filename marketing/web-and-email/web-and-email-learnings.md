---
title: "web-and-email-learnings"
doc-id: "mb-ff30c7a8"
updated: "2026-12-28"
type: marketing
tags: ["marketing", "outside services"]
aliases: ["mb-ff30c7a8"]
---
# Web and Email — Learnings

What goes wrong with Mybizz email and DNS, each with the rule that follows. The current state is in [[[data-mybizz-mgt:marketing/web-and-email/web-and-email-config]]](C:/data-mybizz-mgt/marketing/web-and-email/web-and-email-config.md).

| # | What goes wrong | Rule |
|---|---|---|
| 1 | A service that offers to add DNS records automatically may replace the DMARC record with a shorter one | The DMARC record of mybizz.live is exactly the one in the configuration. A replacement offered by any service is refused. |
| 2 | A domain with two SPF records fails SPF | Exactly one SPF record exists for mybizz.live. A service that needs SPF is added to that one record. |
| 3 | A proxied (orange cloud) DKIM or tracking record breaks mail signing | Every Brevo and EmailOctopus CNAME record is **DNS only** (grey cloud) before it is saved. |
| 4 | Cloudflare locks the records that Email Routing creates | Those records (7 to 10) are never edited or deleted by hand. |
| 5 | Cloudflare Email Sending is a paid service | Email Sending stays unpurchased. Mybizz sends its own mail through Brevo. |
| 6 | Mail to an unknown address would otherwise reach the mailbox | The catch-all stays disabled, so mail to any other mybizz.live address is refused. |
| 7 | A sender name that shows only a brand or only a person is less clear in an inbox | The default sender reads "David from Mybizz", so one glance shows the person and the brand. |

## Links

- **Uses:** [[[data-mybizz-mgt:marketing/web-and-email/web-and-email-config]]](C:/data-mybizz-mgt/marketing/web-and-email/web-and-email-config.md) (current state); [[[data-mybizz-mgt:marketing/web-and-email/web-and-email-reference]]](C:/data-mybizz-mgt/marketing/web-and-email/web-and-email-reference.md) (steps).
- **Topics:** marketing; outside services.
