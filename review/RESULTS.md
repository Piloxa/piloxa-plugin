# Does the carrier have the letter yet?

**Local review · December 26, 2026** · [Source before this change](https://github.com/Piloxa/piloxa-plugin/tree/8eccb9f7dde980aea0c0166f216d6d56f4566185)

The mailing example passed. Three connector configurations use the expected HTTPS host.

## Run it yourself

From a clean Git checkout use Python 3.12. The short example needs no account or installation of packages.

```sh
python3 review/example.py
python3 review/check.py
```

A partner can accept a job before the carrier receives the letter. Another order’s delivery scan is ignored. A changed address requires a new review.

This [fictional event sequence](../REVIEW-EXAMPLE.md) illustrates evidence labels. No postage is bought and no letter is sent. It cannot establish what the recipient read.

## What the checks cover

[The checker](check.py) inspects tracked text for selected credential markers, checks the required review files and tests three synthetic rejection cases. It also reads the connector configuration locally and checks the HTTPS host and path. These checks cannot rule out every security issue. Package results apply only to the dependency lists audited on the review date.

The [workflow](../.github/workflows/evidence.yml) includes checking the tracked text and running the example. This repository has no application build in this check. Look up the exact revision in [GitHub Actions](https://github.com/Piloxa/piloxa-plugin/actions) to distinguish a hosted result from this local review.
