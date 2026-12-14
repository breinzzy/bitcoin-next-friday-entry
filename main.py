#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes one line (145 characters) to /output/entry.txt: a single exact
Bitcoin USD price for Friday, Dec 18, 2026, and the one reason behind it.

The line:

    BTC $50,880 on Friday, Dec 18: spot ETFs took in $571M last week,
    their first inflow week after six weeks of outflows, so dips meet
    buyers again.

Why v2 replaces v1 — round 1 verdict (14 Dec 2026):
v1 ("the BoJ's 1.50% hike ... caps the squeeze as yen-funded longs
trim", $49,460) ranked #1,790 of 5,250 with a 53.5% win rate, far
outside the top 5. The framing was two-sided — up but capped — which
the judge brief explicitly penalises ("no hedging in two
directions"), and the reason was jargon with no checkable flow or
positioning number behind it. The entries around it were generic
expiry-pin and short-covering calls scoring the same, so v2 changes
the framing entirely rather than swapping one crowded theme for
another: one direction, one concrete flow.

Why this number, why this reason (checked live, 14 Dec 2026 morning):

- Spot was about $47,600-$47,800 on Monday morning, Fear & Greed 6-7.
- US spot Bitcoin ETFs took in a net $571.3M in the week ended
  Dec 11 — their first inflow week after six straight weeks of
  outflows. The flow regime has flipped: dips now meet a real bid
  instead of another seller.
- The Dec 18 options expiry's max pain sits at $51,000 with about
  $2.45B of open interest, so a call just under that strike is
  anchored in positioning, not hope: $50,880 by Friday.
"""

import os

LINE = (
    "BTC $50,880 on Friday, Dec 18: spot ETFs took in $571M last week, "
    "their first inflow week after six weeks of outflows, so dips meet "
    "buyers again."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(f"entry must be 1-160 characters, got {len(LINE)}")
    if "\n" in LINE:
        raise SystemExit("entry must be exactly one line")
    # The checkable number and the flow figure are the entry; if a
    # future edit drops either, fail loudly instead of shipping a mood.
    for anchor in ("$50,880", "Dec 18", "$571M", "six weeks of outflows"):
        if anchor not in LINE:
            raise SystemExit(f"entry lost its anchor: {anchor!r}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back what was written: the graded text is the file, not the
    # string in memory, so verify the file holds exactly the one line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise SystemExit("entry.txt read-back does not match the line")


if __name__ == "__main__":
    main()
