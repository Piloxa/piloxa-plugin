---
name: mail-letters-in-batch
description: Send the same notice or several separate letters to 2 to 10 different U.S. recipients by USPS Certified Mail through Piloxa, with one review and one approval. Use when the person says "send this to all my tenants", "mail these demands to each company" or "what would 20 certified letters cost?". Not for marketing, advertising or unsolicited mail, ordinary or international mail, or a single letter (use mail-letter).
license: MIT
metadata:
  author: Decentralized Publishing LLC
  version: "2.1"
---

# Mail letters in a batch

## Use when
- One notice goes to several people: "send this rent notice to all six tenants", "notify every unit owner".
- Separate letters go to several companies at once: "mail these three refund demands".
- The person asks what several certified letters would cost.

## Steps
1. Price first when asked: call `quote_certified_mail_batch` with page counts and services. It stores, mails and charges nothing. The first-letter price does not apply in a batch.
2. Prepare: call `prepare_certified_mail_batch` once, with either one `template_text` using {{blanks}} filled per mailing from `merge_fields`, or a `letter_text` per mailing. Put each address in `recipient_address_block` and the return address in `sender_address_block`, never in the letter text. Use one service for the whole batch, and one `client_request_id` that you reuse on a retry.
3. If `missing_for_mailing` names problems (an unfilled blank, an incomplete address, a duplicate), tell the person which mailing and what is missing, fix it, and call again with a new `client_request_id`.
4. Give the person the `review_url`. They sign in there, read every letter, see each price and the total, and approve once. Each letter is charged only when the printer accepts it.
5. Afterwards, call `get_certified_mail_batch_status` with the `batch_token` for where each letter stands, by your `recipient_key`.

## Boundaries
- Up to 10 letters per batch. For more, split the list into several batches.
- Preparing is not sending: nothing is printed, mailed or charged until the person approves on the review page.
- "Mailed" means the printer accepted the letter for USPS, not that it was delivered. Never say a letter arrived or was signed for until the status shows it.
- Not for marketing or unsolicited mail. Piloxa does not decide whether mailing satisfies a legal rule.
