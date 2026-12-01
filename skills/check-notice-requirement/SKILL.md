---
name: check-notice-requirement
description: Look up whether a U.S. notice has to go by Certified Mail or with a return receipt, the deadline, and who to send it to, from Piloxa's table of cited statutes. Use when the person asks "do I have to send this certified?", "how long does my landlord have to return my deposit?", "how do I dispute this debt?", "is there a deadline to dispute this charge?" or "what notice do I need before suing a business?", before any letter exists. Gives information with sources, not legal advice. Read only.
license: MIT
metadata:
  author: Decentralized Publishing LLC
  version: "2.0"
---

# Check a notice requirement

## Use when
- The person asks whether a letter or notice must go by Certified Mail, registered mail or with a return receipt.
- The person asks about a deadline or who to send a notice to: a security deposit, a repair request, ending a month-to-month tenancy, a demand before suing a business, a debt dispute or a request to stop contact, a credit report dispute, a credit card billing error, cancelling a home-secured loan, or cancelling a door-to-door sale.

## Do not use when
- The person wants a legal opinion on their case, or wants court papers served. Say a lawyer can answer that.
- The person is outside the U.S.

## Steps
1. Call `check_notice_requirement` with `situation` in the person's words and `state` (two-letter code) when known. Leave out account numbers and other private details.
2. If `coverage` is `state_needed`, ask which state and call again.
3. Tell the person each rule: whether Certified Mail is required, the deadline and who to send it to. Give the citation and the link from `source` for each rule. Present it as general information from the cited text, not legal advice.
4. If `coverage` is `not_covered` or `certified_mail_required` is `unknown`, say plainly that Piloxa does not know the rule for this. Never say "not required" in that case. Suggest checking the lease, contract or statute, or a lawyer.
5. Where Certified Mail is not required, you may say it is still a common way to prove when a notice was mailed and delivered.
6. If the person wants to send the notice, draft it using `what_to_include`, then follow the `mail-letter` skill (Certified Mail with the Electronic Return Receipt).

## Boundaries
Answers come only from the tool's table. Never add a rule, a deadline or a delivery method the tool did not return. Nothing is stored, mailed or charged.
