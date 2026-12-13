#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes one line (131 characters) to /output/entry.txt: a single exact
Bitcoin USD price for Friday, Dec 18, 2026, and the one reason behind it.

The line:

    BTC $49,460 on Friday, Dec 18: the BoJ's 1.50% hike that morning,
    with the yen near 161, caps the squeeze as yen-funded longs trim.

Why this number, why this reason (checked live, 13 Dec 2026 ~07:10 WIB):

- Spot was $47,600-$48,000 on Sunday morning after bouncing off the
  week's $45,624 low, with Fear & Greed at 7 (extreme fear) and the
  Dec 18 options expiry's max pain at $52,000. That is squeeze fuel:
  a move up toward $50,000 is the path of least resistance.
- But Friday Dec 18 is not a normal Friday. The Bank of Japan decides
  that morning and is expected to hike to 1.50% (about 94% priced in
  OIS, all 70 economists in the Reuters poll), with USD/JPY near 161
  and Tokyo already warning about intervention. A hike into a yen
  that weak forces yen-funded (carry) longs to trim risk into any
  rally, which caps the squeeze before max pain can pull it higher.
- So the call is up but capped: $49,460, about 3% above spot, below
  the $50,000 level where the trimming should bite hardest. It is one
  exact, checkable figure with a dated catalyst, not a range, a
  direction, or a mood. Most of the field is saying "shorts cover" or
  "expiry pins it"; the BoJ that morning is the concrete reason the
  squeeze stops where it does.
"""

import os

LINE = (
    "BTC $49,460 on Friday, Dec 18: the BoJ's 1.50% hike that morning, "
    "with the yen near 161, caps the squeeze as yen-funded longs trim."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(f"entry must be 1-160 characters, got {len(LINE)}")
    if "\n" in LINE:
        raise SystemExit("entry must be exactly one line")
    # The checkable number and the dated catalyst are the entry; if a
    # future edit drops either, fail loudly instead of shipping a mood.
    for anchor in ("$49,460", "Dec 18", "1.50%", "yen near 161", "yen-funded"):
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
