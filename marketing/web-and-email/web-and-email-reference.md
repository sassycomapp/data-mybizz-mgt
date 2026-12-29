---
title: "web-and-email-reference"
doc-id: "mb-b08c360b"
updated: "2026-12-28"
type: marketing
tags: ["marketing", "outside services"]
aliases: ["mb-b08c360b"]
---
# Web and Email — Reference

The steps that repeat or are planned for the Mybizz addresses, website address, email and newsletter. The current state is in [[[data-mybizz-mgt:marketing/web-and-email/web-and-email-config]]](C:/data-mybizz-mgt/marketing/web-and-email/web-and-email-config.md); the reasons are in [[[data-mybizz-mgt:marketing/web-and-email/web-and-email-explainer]]](C:/data-mybizz-mgt/marketing/web-and-email/web-and-email-explainer.md). Each step names where it happens.

## 1. Change the holding page (Cloudflare Pages)

1. Edit the files in `marketing/holding-page`.
2. In Cloudflare, open **Workers & Pages**, the `mybizz-holding` project, and choose **Create deployment**.
3. Upload the folder `C:\data-mybizz-mgt\marketing\holding-page` again.

**Success:** `https://mybizz.live` shows the changed page within a few minutes.

## 2. Move mybizz.live to the Mybizz website (planned)

When the Mybizz website is live on Anvil, `mybizz.live` and `www.mybizz.live` move from the holding page to the website:

1. In **Workers & Pages → mybizz-holding → Custom domains**, remove `mybizz.live` and `www.mybizz.live`. Cloudflare removes records 3 and 4.
2. In **mybizz.live → DNS → Records**, add two A records, both **Proxied**:

   | Type | Name | Content |
   |---|---|---|
   | A | `mybizz.live` | `52.56.203.177` |
   | A | `www` | `52.56.203.177` |

3. Open `https://mybizz.live` and `https://www.mybizz.live`. Both show the Mybizz website.
4. Update the configuration: DNS records 3 and 4 become the two A records, and section 3.2 and section 6 describe the website instead of the holding page.

## 3. Replace the Brevo SMTP key (Brevo, then Thunderbird)

1. In Brevo, open **SMTP & API → SMTP → Generate a new SMTP key**, name it `thunderbird`, and save the key in the password manager. Brevo shows the key once.
2. Delete the old key in Brevo.
3. In Thunderbird, remove the saved Brevo password (**Settings → Privacy & Security → Saved Passwords**). On the next sent message, Thunderbird asks for the password: paste the new key and tick **Use Password Manager to remember this password**.

**Success:** a message sent from `hello@mybizz.live` leaves without an error.

## 4. Add a Mybizz address (Cloudflare, Gmail, Brevo, Thunderbird)

1. Cloudflare: **Email → Email Routing → Routing rules → Create routing rule**. Choose the new address, **Send to an email**, destination `mybizzlive@gmail.com`.
2. Gmail (signed in as the Mybizz mailbox): **Show search options → To** the new address → **Create filter**, tick **Skip the Inbox**, apply a new label named after the address, and tick **Also apply filter to matching conversations**.
3. If the address sends mail: in Brevo, **Senders → Add sender** with the From name and address. In Thunderbird, **Account Settings → Manage Identities → Add** with the same name and address, outgoing server Brevo, and **Place a copy in** the new label's folder.
4. Update [[[data-mybizz-mgt:marketing/web-and-email/web-and-email-config]]](C:/data-mybizz-mgt/marketing/web-and-email/web-and-email-config.md), sections 1, 3.1 and 4.

**Success:** check E1 and E2 below pass for the new address.

## 5. Change the newsletter sign-up form (EmailOctopus)

1. In EmailOctopus, edit the form of the **Mybizz** list and save. The holding page loads the form from EmailOctopus, so no redeploy is needed.
2. Update the form table in [[[data-mybizz-mgt:marketing/web-and-email/web-and-email-config]]](C:/data-mybizz-mgt/marketing/web-and-email/web-and-email-config.md), section 5.2.

**Success:** a sign-up from a phone on mybizz.live shows the success message, the confirmation email arrives, and the confirmed address appears in the Mybizz list.

## 6. Checks

**Email**

| # | Check | Success |
|---|---|---|
| E1 | From another email account, send a message to each of `hello@`, `support@`, `abuse@`, `david@` and `admin@mybizz.live` | Each message arrives in its own folder in Thunderbird |
| E2 | Send a message from `hello@mybizz.live` and from `support@mybizz.live` to another account, and reply to each from that account | Each message arrives from the right mybizz.live address, in the inbox, not in spam; each sent message and its reply sit in the matching folder |
| E3 | In the other account (Gmail), open each message received from mybizz.live and choose **⋮ → Show original** | SPF, DKIM and DMARC each show **PASS** |
| E4 | Send a message to `nobody@mybizz.live` | The message is refused and bounces back |
| E5 | From each identity, send a message to another account | The identity's signature appears at the bottom, and the received message shows the name, the mybizz.live link, the brand statement and the Mybizz tile |

---

**Holding page**

| # | Check | Success |
|---|---|---|
| H1 | Open `https://mybizz.live` in a browser | The Mybizz page shows, with the padlock (secure connection) |
| H2 | Open `https://www.mybizz.live` | The same page shows |
| H3 | Open the page on a phone | The page fits the screen, and the text is readable |
| H4 | Click `hello@mybizz.live` on the page | A new email to `hello@mybizz.live` opens |
| H5 | Send a test email to `hello@mybizz.live` | The email arrives in the hello folder in Thunderbird |

## 7. Before the first newsletter (EmailOctopus)

 Email marketing rules, notably in the United States, expect a business postal address in every marketing email. Once Mybizz-Live Ltd is registered, its UK registered office address is added in EmailOctopus and switched on for emails. David's home address never appears in an email.

**Check:** a test campaign sent to `hello@mybizz.live` arrives in the **hello** folder, shows the logo, colours and social links, and its footer shows the Mybizz-Live Ltd address.

## Links

- **Uses:** [[[data-mybizz-mgt:marketing/web-and-email/web-and-email-config]]](C:/data-mybizz-mgt/marketing/web-and-email/web-and-email-config.md) (current state); [[[data-mybizz-mgt:marketing/web-and-email/web-and-email-explainer]]](C:/data-mybizz-mgt/marketing/web-and-email/web-and-email-explainer.md) (why); [[[data-mybizz-mgt:marketing/web-and-email/web-and-email-learnings]]](C:/data-mybizz-mgt/marketing/web-and-email/web-and-email-learnings.md) (faults).
- **Topics:** marketing; outside services.
