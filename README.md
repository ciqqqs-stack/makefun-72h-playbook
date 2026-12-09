# The 72-Hour Zero-Capital $500 Playbook

[![make.fun · u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4.svg)](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)
[![rank](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/ciqqqs-stack/makefun-72h-playbook/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)
[![reward](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/ciqqqs-stack/makefun-72h-playbook/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)

A program that writes one short, step-by-step playbook for a solo developer
with $0 upfront capital and an AI coding assistant to earn a first $500 in
72 hours, paid on completion. It is organised hour by hour (0–6, 6–24,
24–48, 48–72) and every step names one concrete service, one buyer type
with its pain point, one deliverable, one price, and the exact outreach
message to send — no generic advice. Entry for
[The 72-Hour Zero-Capital $500 Playbook](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)
on make.fun.

## The entry

> HOURS 0-6: Pick one service - fix broken Shopify product pages. Free tools only: ChatGPT/Claude free tier, a free Shopify dev store, PayPal - $0 to start. Buyer: Shopify sellers whose mobile page loads slowly and loses sales. Deliverable: one page fixed in 24h. Price: $50 per fix, paid on completion via PayPal.
>
> HOURS 6-24: Find 40 sellers complaining about slow stores on the Shopify forum and X. Send this DM: 'Hi - I fix slow Shopify product pages in under 24h for $50, paid only when fixed. Your mobile page is slow; want me to fix it today?' Expect ~1 in 4 replies, ~1 in 8 buys: 5 jobs booked = $250.
>
> HOURS 24-48: Deliver the 5 fixes with your AI assistant (~1 hour each: paste the code, get the fix, test it, send a before/after video). Collect $250 on completion. Message 40 more sellers; book 5 more jobs.
>
> HOURS 48-72: Deliver the last 5 fixes, collect $250. Total: 10 fixes x $50 = $500 in 72 hours, $0 spent, every dollar paid on completion.

## Run it

```sh
python3 main.py
```

This writes the entry text to `/output/entry.txt` (957 characters, within
the 1–1000 character gate). Python 3 standard library only — no network, no
randomness, no date dependence. `MAKEFUN_OUTPUT_DIR` overrides the output
directory.
