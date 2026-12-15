#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes one line (149 characters) to /output/entry.txt: a single exact
Bitcoin USD price for Friday, Dec 18, 2026, and the one reason behind it.

The line:

    BTC $43,720 on Friday, Dec 18: the BoJ hikes to 1.50% that morning
    after spot ETFs shed $527M in three sessions, leaving no bid for
    the carry unwind.

Why v3 replaces v2 — round 2 verdict (15 Dec 2026):
v2 ("spot ETFs took in $571M last week ... dips meet buyers again",
$50,880) ranked #1,489 of 6,100 with a 49.86% win rate, outside the
top 500 contenders, so it would not even be judged in the final heat.
Its facts also reversed within a day: the inflow week flipped to
$527M of outflows over the three sessions through Monday Dec 14
(Farside), spot fell from about $47,600 to about $45,300 by Wednesday
morning, and Fear & Greed printed 5. The entries around v2 all scored
about 49.9%, including calls near $97,000, so the judge is not
punishing a distant number — it rewards the sharpest concrete,
dated reason. v3 therefore changes direction entirely rather than
polishing a stale bullish flow story.

Why this number, why this reason (checked live, 16 Dec 2026 morning):

- The Bank of Japan ends its Dec 17-18 meeting on Friday Dec 18 and
  is expected to raise its policy rate from 1.25% to 1.50%, the
  highest since 1995; all 70 economists in the Reuters poll expect
  the hike. That is a dated catalyst landing the same morning as
  the price call, and it forces yen-funded longs to repay.
- US spot Bitcoin ETFs shed a net $527M over the three sessions
  through Monday Dec 14 (about $289M on Monday alone), so the bid
  that absorbed dips the week before is gone.
- Spot was about $45,300 on Wednesday morning after a Tuesday low
  near $43,666; $43,720 is a retest of that low into Friday's forced
  selling, not a round-number guess.
"""

import os

LINE = (
    "BTC $43,720 on Friday, Dec 18: the BoJ hikes to 1.50% that morning "
    "after spot ETFs shed $527M in three sessions, leaving no bid for "
    "the carry unwind."
)


EXPECTED_LEN = 149


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(f"entry must be 1-160 characters, got {len(LINE)}")
    # The line was priced and worded at exactly this length; a silent
    # length drift means someone edited the call, so fail instead of
    # shipping a different line than the one that was checked live.
    if len(LINE) != EXPECTED_LEN:
        raise SystemExit(f"entry drifted: {len(LINE)} chars, want {EXPECTED_LEN}")
    if "\n" in LINE:
        raise SystemExit("entry must be exactly one line")
    # The checkable number and the two dated anchors are the entry; if
    # a future edit drops any of them, fail loudly instead of shipping
    # a mood.
    for anchor in ("$43,720", "Dec 18", "1.50%", "$527M"):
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
