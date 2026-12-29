---
title: "web-and-email-explainer"
doc-id: "mb-83e32e8f"
updated: "2026-12-28"
type: marketing
tags: ["marketing", "outside services"]
aliases: ["mb-83e32e8f"]
---
# Web and Email — Explainer

How the Mybizz website address, the Mybizz email addresses and the Mybizz newsletter work, and why each is built this way. The current settings are in [[[data-mybizz-mgt:marketing/web-and-email/web-and-email-config]]](C:/data-mybizz-mgt/marketing/web-and-email/web-and-email-config.md); the steps that repeat are in [[[data-mybizz-mgt:marketing/web-and-email/web-and-email-reference]]](C:/data-mybizz-mgt/marketing/web-and-email/web-and-email-reference.md); the rules learned are in [[[data-mybizz-mgt:marketing/web-and-email/web-and-email-learnings]]](C:/data-mybizz-mgt/marketing/web-and-email/web-and-email-learnings.md). Sign-in details are kept privately and are not in this repository.

## What Mybizz has

Mybizz has five working mybizz.live email addresses at no cost. Each address has its own folder in Thunderbird, holding the mail it receives and the mail sent from it.

| Address | Use | Sends mail |
|---|---|---|
| `hello@mybizz.live` | The main business address: every Mybizz account, marketing, teardowns and general enquiries | Yes; the default sender |
| `support@mybizz.live` | Client support, as named in the Mybizz-FDA legal policies | Yes |
| `abuse@mybizz.live` | Abuse reports, as named in the Mybizz-FDA operations plan | No; receives only |
| `david@mybizz.live` | David's named work address: the primary email of David's LinkedIn account | No; receives only |
| `admin@mybizz.live` | Sign-ins for the administration of Mybizz services | No; receives only |

Mail sent to any other mybizz.live address is refused.

## How email works

| Part | Service | What it does | Cost |
|---|---|---|---|
| Receiving | Cloudflare Email Routing | Takes mail sent to the five addresses and passes it to the Mybizz mailbox, `mybizzlive@gmail.com` | Free |
| Mailbox | Gmail, `mybizzlive@gmail.com` | Stores the mail and sorts each address's mail into its own label: `hello`, `support`, `abuse`, `David`, `admin` | Free |
| Sending | Brevo, free plan | Sends the outgoing mail of `hello@` and `support@`, signed for mybizz.live so it passes SPF, DKIM and DMARC (the three tests that prove a message really comes from mybizz.live) | Free up to 300 emails a day |
| Reading and writing | Thunderbird | Shows each label as a folder, sends through Brevo, and files each sent message in the folder of the address it was sent from | Free |

- **Why Cloudflare:** the mybizz.live DNS records are managed in Cloudflare, so the routing is set up in the same dashboard.
- **Why a dedicated Gmail mailbox:** Mybizz mail stays apart from all other mail and can be handed to a helper on its own.
- **Why Brevo for sending:** Brevo signs each message for mybizz.live, so messages land in the inbox, not in spam.
- **Brevo's role:** Brevo carries Mybizz's own business mail only. Brevo is not part of any Mybizz product.
- **The Gmail address stays private:** senders and recipients only ever see the mybizz.live addresses.

## How the holding page works

| Part | Service | What it does | Cost |
|---|---|---|---|
| The page | `marketing/holding-page/` in `data-mybizz-mgt` | Holds the page (`index.html`), the privacy notice (`privacy.html`) and the icons (`favicon.ico`, `mybizz-smile-mark-disc-800.png`) | Free |
| Hosting | Cloudflare Pages | Serves the page at `mybizz.live` and `www.mybizz.live` | Free |

- **Only two addresses change:** `mybizz.live` and `www.mybizz.live`. The app addresses (`mb-1-fda-app1`, `mb-2-subs-app1`, `mb-3-cs-app1`, `mb-4-ecom-app1`, `mgmt`) and every email record stay unchanged.
- **When the Mybizz website is live:** the two custom domains are removed from the Cloudflare Pages project, and the two A records pointing to `52.56.203.177` (Proxied) are added back.

## How the newsletter works

- EmailOctopus holds the **Mybizz** list. Its free plan sends the newsletter and the launch emails.
- The holding page at mybizz.live carries an EmailOctopus sign-up form. Every sign-up confirms by email (double opt-in), so only confirmed addresses join the list.
- **Why double opt-in:** it keeps mistyped and fake addresses off the list and records each subscriber's consent, as UK and EU rules expect.
- EmailOctopus sends with the domain mybizz.live, signed so the mail passes the same checks as the Brevo mail.

## Links

- **Uses:** [[[data-mybizz-mgt:marketing/web-and-email/web-and-email-config]]](C:/data-mybizz-mgt/marketing/web-and-email/web-and-email-config.md) (settings); [[[data-mybizz-mgt:marketing/web-and-email/web-and-email-reference]]](C:/data-mybizz-mgt/marketing/web-and-email/web-and-email-reference.md) (steps); [[[data-mybizz-mgt:marketing/web-and-email/web-and-email-learnings]]](C:/data-mybizz-mgt/marketing/web-and-email/web-and-email-learnings.md) (faults).
- **Topics:** marketing; outside services.
