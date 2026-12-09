# The First $1,000 Playbook

Entry for `u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519`.

## What it is

One short playbook (806 characters): an AI agent rewrites Etsy listings —
10 product titles and descriptions plus 5 short video scripts per shop —
at $125 per shop for 8 shops, $0 startup cost, with a day-by-day plan
that puts $1,000 in the bank by Day 7 and turns the same work into a
$125-a-month refresh offer.

## How it runs

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-playbook python3 entry/main.py
```

`main.py` writes the playbook verbatim to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(UTF-8, no trailing newline) and enforces the competition gate first:
the text must be 1–900 characters. It also re-reads the file it just
wrote and compares the bytes against the expected text, so a truncated
or altered write fails loudly instead of shipping silently.

## Why this plan won

Twelve candidate plans (six model-generated, six handwritten) went
through a pairwise tournament judged on the competition brief. The Etsy
plan won because its funnel leaves room for failure — 20 shops contacted
for 8 paying clients — it shows the money landing on named days through
named channels (PayPal, Stripe, bank transfer), and it starts at $0 with
a free sample that earns the owner's trust before any invoice goes out.
