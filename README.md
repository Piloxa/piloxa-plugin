# Piloxa: Certified Mail for Claude, Cursor and Grok

Piloxa — the physical-mail action layer for AI agents. Prepare, send and track
USPS Certified Mail to any U.S. address. A person reviews and pays on Piloxa's
own page before anything is mailed.

A person's first letter is $9.95 (one or two pages, Certified Mail with
tracking). After that, one page is $12.97 with tracking, $15.97 with the
Electronic Return Receipt, $24.21 with the Evidence Pack or $50.10 as a Deadline
Notice. The review link always remains available.

Your agent writes the letter, or takes a document you already have; Piloxa
prints it, puts it in an envelope, pays the postage and hands it to the Postal
Service, with USPS tracking and an optional **Electronic Return Receipt** — the
electronic record of who signed for it.

**Nothing is paid for or mailed until a person approves the exact total.**
In Claude, payment happens only on the review link: the person reads the exact
pages that will print, checks the recipient and the total, and pays and
authorizes there. The plugin never pays or charges anything from inside the
conversation. No account and no sign-in is needed to look.

- First letter (one or two pages, Certified with tracking): **$9.95** all in, once per account
- One page, Certified with Electronic Return Receipt: **$15.97** all in
- One page, Certified with tracking only: **$12.97** all in
- One page with the Evidence Pack (Certificate of Mailing, 7-year record): **$24.21**
- One page as a Deadline Notice (plus a same-day First-Class copy): **$50.10**
- Up to 5 printed pages; longer letters cost a little more per page.
- Printing, the envelope and the postage are included. Nothing is added at
  checkout. No subscription, no minimum.
- United States destinations only.

## Install

**Claude (claude.ai, Claude Desktop, Cowork and Claude Code)**

Nothing to paste: no key, no sign-in. On claude.ai and Claude Desktop, add
`https://piloxa.com/mcp` as a custom connector (Settings, Connectors, Add custom
connector). In Claude Code, run:

```
/plugin marketplace add Piloxa/piloxa-plugin
/plugin install piloxa@piloxa
```

**Grok Bot and Cursor**

Install **Piloxa** from the Marketplace (Grok Bot: Marketplace in the sidebar,
then Add). Nothing to paste: no key, no sign-in. Then ask your bot to mail a
letter, or type `@` to attach the connector to a task.

Until the listing appears there, a Grok Bot or grok.com user can add
`https://piloxa.com/mcp` as a custom connector, and a Cursor or Grok Build user can
run:

```
grok mcp add --transport http piloxa https://piloxa.com/mcp
```

**Software on the xAI API**

```python
from xai_sdk.tools import mcp
chat = client.chat.create(
    model="grok-4.7",
    tools=[mcp(server_url="https://piloxa.com/mcp", server_label="piloxa")],
)
```

**Any assistant that takes a connector address**

Add `https://piloxa.com/mcp` as a custom connector. It is a Streamable HTTP MCP
server and needs no sign-in.

## What the plugin contains

| Piece | What it does |
| --- | --- |
| `piloxa` connector | The tools below, at `https://piloxa.com/mcp` |
| `mail-letter` skill | The main flow: when to use Piloxa and when not, composing a letter versus printing an existing document word for word, the services and prices, and what the agent may and may not say afterwards |
| `check-letter-readiness` skill | Read-only check of a draft: page count, missing address parts or placeholders, the recommended service and the exact price |
| `check-notice-requirement` skill | Whether a U.S. notice must go certified or with a return receipt, the deadline and who to send it to, from a table of cited statutes |
| `send-demand-letter`, `mail-legal-notice` skills | Drafting and mailing reminders for demand letters and formal notices (notice to cure, lease termination, intent to sue) |
| `mail-letters-in-batch` skill | The same notice or separate letters to 2 to 10 recipients, with one review and one approval |
| `track-certified-letter`, `preserve-mailing-evidence` skills | Where a letter is, what a USPS status means, and what proof of mailing the person keeps |

Each platform's manifest points at its own connector config, so Piloxa can tell
which marketplace an install came from: `.mcp.json` (Claude,
`?src=marketplace:claude-plugin`), `mcp.json` (Cursor,
`?src=marketplace:cursor`) and `grok-mcp.json` (Grok,
`?src=marketplace:xai`). The tag is the only difference; all three reach the
same server.

### Tools

Read only (nothing stored, mailed or charged): `check_notice_requirement`,
`check_certified_letter`, `quote_certified_letter`,
`compare_certified_mail_services`, `quote_certified_mail_batch`,
`explain_certified_mail_status`, `search` and `fetch`.

Prepare (creates an unsent draft and returns the review link; nothing is mailed
or charged until the person approves there): `prepare_certified_letter`,
`prepare_certified_mail_batch`, `create_followup_draft`.

Status: `get_certified_letter_status` and `get_certified_mail_batch_status` say
where a mailing stands. A letter counts as sent only from VENDOR_ACCEPTED on.

The person's own letters from earlier chats, once they connect this chat:
`connect_my_letters`, `list_my_letters`, `get_my_letter`.

In-agent payment (`authorize_certified_letter`) is not offered in Claude. It
exists only for agent platforms that supply a Stripe shared payment token;
everywhere else the person pays on the review link.

Prices come from Piloxa's own stored rate table. No tool calls an
outside service at quote time, and none checks the address — that happens later, on the
review page, before anyone pays.

## What this plugin sends, and where

The plugin has no code of its own: eight skills (plain instructions) and one
remote connector. It runs nothing on your machine, reads no files, environment variables
or credentials, and installs no packages.

The only place it sends anything is `https://piloxa.com/mcp`, Piloxa's own server,
and only when the agent calls one of the tools above. What goes there is
what the tool needs to do its job:

- `quote_certified_letter`: a page count and the chosen service. Nothing personal.
- `prepare_certified_letter`: the recipient's name and mailing address, the
  return address, the service, and the document (the letter text, or a PDF).
- `get_certified_letter_status`: the identifier of a letter already prepared.

Nothing else from the conversation is sent. The plugin does not read Claude's
memory, chat history or files. Nothing is charged or mailed without the person approving
the exact total: payment happens on the review page, on Stripe's card form.
Card details never reach Piloxa.

Once a person pays and approves, Piloxa hands the document and the addresses to
its printing partner, which prints and mails it through USPS, and asks USPS for
tracking and the return receipt.

## Privacy

Full policy: [piloxa.com/privacy](https://piloxa.com/privacy). In short: Piloxa
does not sell personal information, does not use it for advertising and does not
train models on it. A document that is prepared but never paid for is deleted
after 24 hours, or after 7 days once it has a review link. The record of a mailing
that went out (the locked document, its fingerprint, the addresses, the tracking
history and the receipt) is kept so that it can serve as evidence, for as long as
the account is open and for six years after the mailing, unless the person asks
for it to be deleted sooner. Write to support@piloxa.com to get a copy, correct
or delete anything Piloxa holds.

## What you keep afterwards

The document exactly as it printed, its SHA-256 fingerprint, the recipient, the
date it entered the mail, the USPS tracking number and the delivery result, held
together as one mailing record.

## Limits

- United States addresses only.
- Certified Mail proves mailing and delivery, not the contents of the envelope.
  That is why Piloxa keeps the exact document alongside the record.
- Piloxa is a mailing and record-keeping service, not a law firm, and gives no
  legal advice.

## Support

support@piloxa.com · [piloxa.com](https://piloxa.com) ·
[Privacy](https://piloxa.com/privacy) · [Terms](https://piloxa.com/terms)

Piloxa is operated by Decentralized Publishing LLC, Irvine, California. This
repository documents and configures the hosted connector; the service itself is
not open source.
