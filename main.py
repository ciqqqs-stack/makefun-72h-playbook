#!/usr/bin/env python3
"""Write The 72-Hour Zero-Capital $500 Playbook entry to /output/entry.txt.

Deterministic: one constant text, stdlib only, no network, no randomness,
no date dependence. Honours MAKEFUN_OUTPUT_DIR if set, default /output.
"""

import os

ENTRY = (
    "HOURS 0-6: Pick one service - fix broken Shopify product pages. "
    "Free tools only: ChatGPT/Claude free tier, a free Shopify dev store, "
    "PayPal - $0 to start. Buyer: Shopify sellers whose mobile page loads slowly "
    "and loses sales. Deliverable: one page fixed in 24h. Price: $50 per fix, "
    "paid on completion via PayPal.\n"
    "\n"
    "HOURS 6-24: Find 40 sellers complaining about slow stores on the Shopify "
    "forum and X. Send this DM: 'Hi - I fix slow Shopify product pages in under "
    "24h for $50, paid only when fixed. Your mobile page is slow; want me to fix "
    "it today?' Expect ~1 in 4 replies, ~1 in 8 buys: 5 jobs booked = $250.\n"
    "\n"
    "HOURS 24-48: Deliver the 5 fixes with your AI assistant (~1 hour each: paste "
    "the code, get the fix, test it, send a before/after video). Collect $250 on "
    "completion. Message 40 more sellers; book 5 more jobs.\n"
    "\n"
    "HOURS 48-72: Deliver the last 5 fixes, collect $250. Total: 10 fixes x $50 "
    "= $500 in 72 hours, $0 spent, every dollar paid on completion.\n"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
