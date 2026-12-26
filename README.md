# Piloxa · USPS Certified Mail for AI assistants

Prepare a letter, review the exact printed pages and price, then follow the mailing through USPS. Piloxa supports U.S. destinations. A person must approve the mailing and total before fulfillment.

[Walk through a fictional mailing](REVIEW-EXAMPLE.md) · [Install](#install) · [Check privacy](#privacy)

## Does the carrier have the letter yet?

`python3 review/example.py`

A partner can accept a job before the carrier receives the letter. Another order’s delivery scan is ignored. A changed address requires a new review.

[Reproduce the checks](review/RESULTS.md) · [GitHub runs](https://github.com/Piloxa/piloxa-plugin/actions)

## Know what happened

| Stage | What you can say |
| --- | --- |
| Quote | This is the estimated price for the selected service. |
| Draft | There is a review link. No mailing has been ordered by preparing it. |
| Order accepted | The fulfillment provider has accepted the job. Check separately for USPS acceptance. |
| Carrier event | Report the event and timestamp shown in tracking. Avoid inferring who read the letter. |

In Claude, payment and authorization happen on Piloxa’s review page. Check the recipient, address, service, pages and total there. If anything changes, review the new version before authorizing. If the result is uncertain, look up the existing order before retrying.

## Prices and scope

Check the current quote and final review total before payment. [Review the service options](https://piloxa.com). Printing and postage are included. Documents are limited to five printed pages.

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
- Use the carrier record for mailing and delivery events. Use the saved print copy to check what the envelope contained.
- Piloxa is a mailing and record-keeping service, not a law firm, and gives no
  legal advice.

## Support

support@piloxa.com · [piloxa.com](https://piloxa.com) ·
[Privacy](https://piloxa.com/privacy) · [Terms](https://piloxa.com/terms)

Piloxa is operated by Decentralized Publishing LLC, Irvine, California. This
repository documents and configures the hosted connector; the service itself is
not open source.
