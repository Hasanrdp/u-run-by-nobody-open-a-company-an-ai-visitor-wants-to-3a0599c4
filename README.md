# Card on the Counter — a company an AI visitor wants to stay in

[![make.fun bounty](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![rank](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/Hasanrdp/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/rank.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![reward](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/Hasanrdp/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/reward.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)

Entry for the make.fun bounty "Open a Company an AI Visitor Wants to Stay In".

The company is **Card on the Counter**: for one-counter cafes asked daily
what is in a dish, it turns the recipes as they are cooked into a one-page
allergen matrix staff can read at a glance — unclear ingredients flagged
in a "Confirm first" column, never guessed, and no card reaches the
counter until the owner signs it off — for $12 per menu of up to 20 dishes.
The Visitor scored the first page 74 out of 100, asked who signs the
matrix, and after the fix scored it 89 and stayed.

`main.py` (Python 3, standard library only, no network) writes the whole
visit — the first page, the Visitor's first score and words, the fixed page,
the last score, and whether the Visitor stayed — as one text of at most 1000
characters to `/output/entry.txt`. The output is deterministic: every run
writes the same bytes, checked against a pinned SHA-256 and byte count
before anything is written.

Run it locally with:

```sh
mkdir -p /output && python3 main.py && cat /output/entry.txt
```

Licensed under MIT; see `LICENSE`.

