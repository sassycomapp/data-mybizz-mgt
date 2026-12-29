---
title: "web-and-email-config"
doc-id: "mb-cc98914f"
updated: "2026-12-28"
type: marketing
tags: ["marketing", "outside services"]
aliases: ["mb-cc98914f"]
---
# Web and Email — Configuration

The current state of the Mybizz addresses, DNS records, email sending, newsletter and holding page. The reasons are in [[[data-mybizz-mgt:marketing/web-and-email/web-and-email-explainer]]](C:/data-mybizz-mgt/marketing/web-and-email/web-and-email-explainer.md); the steps that repeat are in [[[data-mybizz-mgt:marketing/web-and-email/web-and-email-reference]]](C:/data-mybizz-mgt/marketing/web-and-email/web-and-email-reference.md). Sign-in details and passwords are kept privately and are not in this repository.

## 1. Email addresses

Mybizz has five working mybizz.live email addresses at no cost. Each address has its own folder in Thunderbird, holding the mail it receives and the mail sent from it.

| Address | Use | Sends mail |
|---|---|---|
| `hello@mybizz.live` | The main business address: every Mybizz account, marketing, teardowns and general enquiries | Yes; the default sender |
| `support@mybizz.live` | Client support, as named in the Mybizz-FDA legal policies | Yes |
| `abuse@mybizz.live` | Abuse reports, as named in the Mybizz-FDA operations plan | No; receives only |
| `david@mybizz.live` | David's named work address: the primary email of David's LinkedIn account | No; receives only |
| `admin@mybizz.live` | Sign-ins for the administration of Mybizz services | No; receives only |

Mail sent to any other mybizz.live address is refused.

Every address is received through Cloudflare Email Routing into the Mybizz mailbox, where Gmail filters file each address's mail under its own label (`hello`, `support`, `abuse`, `David`, `admin`). Brevo sends the outgoing mail of `hello@` and `support@`.

## 2. DNS records of mybizz.live

A DNS record is one line of the domain's address book: it tells the internet where a name such as `www.mybizz.live` or the mail for `mybizz.live` goes.

| # | Type | Name | Content | Proxy status | Purpose | Set by | Change rule |
|---|---|---|---|---|---|---|---|
| 1 | A | `mb-3-cs-app1` | `52.56.203.177` | Proxied | Mybizz-CS App 1 on Anvil | PDLF build | Never change from marketing work |
| 2 | A | `mb-4-ecom-app1` | `52.56.203.177` | Proxied | mb-4-ecom App 1 on Anvil | PDLF build | Never change from marketing work |
| 3 | CNAME | `mybizz.live` | `mybizz-holding.pages.dev` | Proxied | Holding page | Cloudflare Pages (custom domain) | Changed only by the steps in the reference, section 2 |
| 4 | CNAME | `www` | `mybizz-holding.pages.dev` | Proxied | Holding page | Cloudflare Pages (custom domain) | Changed only by the steps in the reference, section 2 |
| 5 | MX | `mybizz.live` | `route1.mx.cloudflare.net` (priority 42) | DNS only, locked | Receives mybizz.live mail | Email Routing | Locked by Cloudflare |
| 6 | MX | `mybizz.live` | `route2.mx.cloudflare.net` (priority 28) | DNS only, locked | Receives mybizz.live mail | Email Routing | Locked by Cloudflare |
| 7 | MX | `mybizz.live` | `route3.mx.cloudflare.net` (priority 25) | DNS only, locked | Receives mybizz.live mail | Email Routing | Locked by Cloudflare |
| 8 | TXT | `cf2024-1._domainkey` | `v=DKIM1; h=sha256; k=rsa; p=…` | DNS only, locked | Cloudflare's mail signature | Email Routing | Locked by Cloudflare |
| 9 | TXT | `mybizz.live` | `v=spf1 include:_spf.mx.cloudflare.net ~all` | DNS only | SPF: the servers allowed to handle mybizz.live mail | Email Routing | Exactly one SPF record exists for mybizz.live |
| 10 | TXT | `mybizz.live` | `brevo-code:24c7a7846433b9af4cf47…` | DNS only | Proves to Brevo that Mybizz owns mybizz.live | Brevo set-up | Keep while Brevo sends Mybizz mail |
| 11 | CNAME | `brevo1._domainkey` | `b1.mybizz-live.dkim.brevo.com` | DNS only | Brevo's mail signature (DKIM) | Brevo set-up | Must stay DNS only |
| 12 | CNAME | `brevo2._domainkey` | `b2.mybizz-live.dkim.brevo.com` | DNS only | Brevo's mail signature (DKIM) | Brevo set-up | Must stay DNS only |
| 13 | TXT | `_dmarc` | `v=DMARC1; p=none; rua=mailto:rua@dmarc.brevo.com` | DNS only | DMARC: tells receiving servers how to treat mail that fails the checks | Brevo set-up | Exactly this content. Services that offer to add DNS records automatically may try to replace it with a shorter DMARC record; the replacement is refused |
| 14 | CNAME | `eo._domainkey` | `eo._domainkey.e9c9bfac02.californicus.eoidentity.com` | DNS only | EmailOctopus's mail signature (DKIM) | EmailOctopus set-up | Must stay DNS only |
| 15 | CNAME | `eom` | `eom.e9c9bfac02.californicus.eoidentity.com` | DNS only | EmailOctopus sending (return path) | EmailOctopus set-up | Must stay DNS only |
| 16 | CNAME | `eot` | `eot.e9c9bfac02.californicus.eoidentity.com` | DNS only | EmailOctopus link and open tracking | EmailOctopus set-up | Must stay DNS only |
| 17 | CNAME | `119406118` | `119406118.e9c9bfac02.californicus.eoidentity.com` | DNS only | EmailOctopus domain verification | EmailOctopus set-up | Must stay DNS only |
| 18 | A | `mb-1-fda-app1` | `52.56.203.177` | Proxied | Mybizz-FDA App 1 on Anvil | PDLF build | Never change from marketing work |
| 19 | A | `mgmt` | `52.56.203.177` | Proxied | Management app (`mb-5-mgmt`) on Anvil | App set-up | Never change from marketing work |
| 20 | A | `mb-2-subs-app1` | `52.56.203.177` | Proxied | Mybizz-Subs App 1 on Anvil | PDLF build | Never change from marketing work |

### 2.1 Web addresses

| Address | Use | State |
|---|---|---|
| `mybizz.live` | Website and email | Working |
| `mgmt.mybizz.live` | Management app: client registration, payment, and the Google and WhatsApp sign-up link | Address working |
| `demo-cs.mybizz.live` | Mybizz-CS demo app | Not set up |
| `demo-subs.mybizz.live` | Mybizz-Subs demo app | Not set up |
| `demo-ecom.mybizz.live` | Mybizz-Ecom demo app | Not set up |
| `media.mybizz.live` | Help videos, in Cloudflare R2 storage | Not set up |

Client instances use the client's own domain. App 2 and App 3 of each project have no web address.

## 3. Cloudflare

| Item | Value |
|---|---|
| Account | The Mybizz owner's Google account, signed in with Google and protected by that account's 2-step verification |
| Domain in the account | `mybizz.live` (the only domain) |
| Domain registrar | Namecheap holds the registration; Cloudflare manages the DNS records |
| SSL/TLS encryption mode | Full. Anvil custom domains fail with a certificate error under Full (strict) |
| Workers | None |

### 3.1 Email Routing (receiving)

| Setting | Value |
|---|---|
| Status | Enabled |
| Destination address | `mybizzlive@gmail.com` (Verified) |
| Routing rule | `hello@mybizz.live` → Send to an email → `mybizzlive@gmail.com` (Active) |
| Routing rule | `support@mybizz.live` → Send to an email → `mybizzlive@gmail.com` (Active) |
| Routing rule | `abuse@mybizz.live` → Send to an email → `mybizzlive@gmail.com` (Active) |
| Routing rule | `david@mybizz.live` → Send to an email → `mybizzlive@gmail.com` (Active) |
| Routing rule | `admin@mybizz.live` → Send to an email → `mybizzlive@gmail.com` (Active) |
| Catch-all | Disabled: mail to any other address is refused |

### 3.2 Pages (the holding page)

| Setting | Value |
|---|---|
| Project | `mybizz-holding` (Direct Upload) |
| Address on Cloudflare | `https://mybizz-holding.pages.dev` |
| Custom domains | `mybizz.live` and `www.mybizz.live`, both Active |
| Content | The folder `C:\data-mybizz-mgt\marketing\holding-page` (`index.html`, `favicon.ico`, `mybizz-smile-mark-disc-800.png`) |

Changing the page is in the reference, section 1. To change the page: edit the files in `marketing/holding-page`, then open the `mybizz-holding` project, choose **Create deployment**, and upload the folder again.

### 3.3 Email Address Obfuscation

Cloudflare hides email addresses on Mybizz web pages from robots that collect addresses. Visitors see and click the addresses as normal.

---

### 3.4 Not in use

| Service       | Status                                                                                                                                                                                                                                                   |
| ------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Email Sending | Not used. Mybizz sends its own mail through Brevo. Email Sending is a paid Cloudflare service and stays unpurchased.                                                                                                                                     |
| Workers       | None created                                                                                                                                                                                                                                             |
| R2 storage    | No bucket in the account. R2's role in the Mybizz products is set out in [[[default:specifications-global/spec-client-instance-hosting\|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md). |

## 4. Brevo and Thunderbird

Brevo, free plan, carries Mybizz's own business mail only. Brevo is not part of any Mybizz product. The domain `mybizz.live` is authenticated in Brevo with DNS records 10 to 13. Brevo's two senders:

| Sender  | From name      | Address               |
| ------- | -------------- | --------------------- |
| Default | Mybizz         | `hello@mybizz.live`   |
| Support | Mybizz Support | `support@mybizz.live` |

Thunderbird sends through Brevo with the SMTP key named `thunderbird`, stored in the password manager.

**Outgoing server:**

| Setting               | Value                                                |
| --------------------- | ---------------------------------------------------- |
| Description           | Brevo                                                |
| Server Name           | `smtp-relay.brevo.com`                               |
| Port                  | `587`                                                |
| Connection security   | STARTTLS                                             |
| Authentication method | Normal password                                      |
| User Name             | The Brevo SMTP login, stored in the password manager |

**Identities:**

| Your Name           | Email Address         | Outgoing Server              | Copies & Folders: Place a copy in          |
| ------------------- | --------------------- | ---------------------------- | ------------------------------------------ |
| `David from Mybizz` | `hello@mybizz.live`   | Brevo - smtp-relay.brevo.com | Other: **hello** on mybizzlive@gmail.com   |
| `Mybizz Support`    | `support@mybizz.live` | Brevo - smtp-relay.brevo.com | Other: **support** on mybizzlive@gmail.com |

The default identity is **David from Mybizz <hello@mybizz.live>**.

**Signatures:**

| Identity                              | Signature file (in `C:\data-mybizz-mgt\marketing\brand-assets\`) | Signer         |
| ------------------------------------- | ---------------------------------------------------------------- | -------------- |
| David from Mybizz <hello@mybizz.live> | `signature-hello.html`                                           | David          |
| Mybizz Support <support@mybizz.live>  | `signature-support.html`                                         | Mybizz Support |

Each signature has four lines: the signer's name in bold, a link to mybizz.live, the brand statement in Professional Blue at 16 pixels (two pixels larger than the rest), and the smiling M tile at 48 pixels. The sender's address is left out, because every email already shows it. Thunderbird places its standard `-- ` separator line above every signature. The tile comes from `mybizz-smile-mark-96.png` in the same folder; Thunderbird embeds it in each email, so it shows in every mail program without the reader allowing images from the internet. The signature carries a first name only: no surname, phone number or postal address. Teardowns and EmailOctopus emails do not use these signatures; teardowns are signed "Mybizz", and EmailOctopus adds its own footer.

## 5. EmailOctopus

| Item                     | Value                                                     |
| ------------------------ | --------------------------------------------------------- |
| Service                  | EmailOctopus, free plan                                   |
| Address                  | `https://emailoctopus.com`                                |
| Signs in with            | `hello@mybizz.live` and its password (password manager)   |
| Card or billing          | None                                                      |
| List                     | Mybizz                                                    |
| Sending domain           | `mybizz.live`, verified (DNS records 14 to 17, section 2) |
| Sender address           | `hello@mybizz.live`, verified                             |
| Postal address in emails | Kept out                                                  |
| 2-step verification      | On, by authentication app                                 |
| Google sign-in           | Not linked: one sign-in method only                       |

### 5.1 Brand kit

| Item             | Value                                                                                 |
| ---------------- | ------------------------------------------------------------------------------------- |
| Logo             | `mybizz-smile-mark-disc-800.png`                                                      |
| Primary colour   | Professional Blue `#0200BD`                                                           |
| Secondary colour | `#004FDA`, the secondary colour of the Professional Blue palette in `m3-custom-theme` |
| Heading          | Roboto, 24 px, bold                                                                   |
| Body text        | Roboto, 16 px, regular                                                                |

**Social links:**

| Platform  | Link                                   |
| --------- | -------------------------------------- |
| YouTube   | `https://www.youtube.com/@mybizzlive`  |
| Facebook  | `https://www.facebook.com/mybizzlive`  |
| Instagram | `https://www.instagram.com/mybizzlive` |
| TikTok    | `https://www.tiktok.com/@mybizzlive`   |

LinkedIn is added once the Mybizz-Live company page exists.

- **Why these colours and fonts:** emails then match the Mybizz app, the logo and every channel.
- **Why 16 px body text:** smaller text is hard to read on a phone, where most emails are opened.

### 5.2 Sign-up form and double opt-in

The holding page at mybizz.live carries an EmailOctopus sign-up form that adds subscribers to the **Mybizz** list.

| Item             | Value                                                                                                         |
| ---------------- | ------------------------------------------------------------------------------------------------------------- |
| Form type        | Inline, template **Marie**                                                                                    |
| Form ID          | `059a6656-e679-11f1-80ee-21200a5a1eff`                                                                        |
| Heading          | Be the first to know when Mybizz launches                                                                     |
| Text             | Get an email the day Mybizz opens, then occasional news. Unsubscribe any time.                                |
| Button           | Notify me, Professional Blue `#0200BD`; form padding 6 px top, left and right                                 |
| Consent checkbox | On: "I agree to receive emails from Mybizz about its launch, news and offers. I can unsubscribe at any time." |
| Bot protection   | Google reCAPTCHA, on; the holding page carries Google's required notice                                       |
| Success message  | Thanks. Please check your inbox to confirm.                                                                   |

**Double opt-in** (list settings → Consent & customisation → Double opt-in): on. Every sign-up gets a confirmation email and joins the list only after clicking its button.

| Confirmation email     | Value                                            |
| ---------------------- | ------------------------------------------------ |
| Sending from (name)    | Mybizz                                           |
| Sending from (address) | `hello@mybizz.live`                              |
| Subject                | Please confirm your email for Mybizz             |
| Title                  | Confirm your email                               |
| Button                 | Yes, keep me updated                             |
| Colours                | Background `#F7F7F7`; title and button `#0200BD` |

## 6. Holding page

`mybizz.live` and `www.mybizz.live` show one Mybizz page: the white Mybizz logo (smiling M mark and wordmark) on Professional Blue, the line "Online business software for consultants and service businesses – One platform. One price. Your customers. Your data.", "Launching soon", a sign-up form, and a link to `hello@mybizz.live`.

The sign-up form is EmailOctopus's, loaded from EmailOctopus; its settings are in section 5. Below the form, the page carries Google's reCAPTCHA notice and a link to the Mybizz privacy notice, `privacy.html` (mybizz.live/privacy.html). The privacy notice names David, trading as Mybizz, as responsible for the information, with `hello@mybizz.live` as the contact; once Mybizz-Live Ltd is registered, the company replaces him there. The page layout grows with its content, so it scrolls on a phone.

## Links

- **Uses:** [[[data-mybizz-mgt:marketing/web-and-email/web-and-email-explainer]]](C:/data-mybizz-mgt/marketing/web-and-email/web-and-email-explainer.md) (why); [[[data-mybizz-mgt:marketing/web-and-email/web-and-email-reference]]](C:/data-mybizz-mgt/marketing/web-and-email/web-and-email-reference.md) (steps); [[[data-mybizz-mgt:marketing/web-and-email/web-and-email-learnings]]](C:/data-mybizz-mgt/marketing/web-and-email/web-and-email-learnings.md) (faults).
- **Topics:** marketing; outside services.
