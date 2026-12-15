#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason -- make.fun entry.

Tape I am pricing from (Tue 15 Dec 2026, evening WIB):
BTC had broken down from a cluster around $47,600 (closes of
$47,625 on 12 Dec and $47,601 on 13 Dec), printed lower highs
($48,745, then $48,032, then $47,301), flushed intraday to
$43,675 on 15 Dec, and was bought back to about $45,822 the
same day. Next Friday is 18 Dec 2026. The gate wants one line
of 1-160 characters; the judge wants one exact dated dollar
figure plus one concrete market reason, plainly said, no hype.

Five angles I drafted and scored against those criteria:

1. Reclaim / short squeeze (CHOSEN). The $43,675 flush was
   bought back above $45,800 within the session, which traps
   anyone who shorted the breakdown late. Their covering is
   forced buying, and thin pre-Christmas books mean that
   covering moves price further than it would in a deep book,
   toward the $47,600 breakdown shelf. Price $47,238 sits just
   under that shelf, where the squeeze would meet the first
   real supply. One mechanism (positioning into thin
   liquidity), one direction, grounded in today's tape.
2. Continuation. Every bounce has been sold into lower highs
   since $48,745, so thin holiday books leave the flush low
   exposed again; price near $44,386. Credible and simple, but
   it is the obvious trend call most of the field will make,
   and it ignores that today's flush was aggressively bought.
3. Breakdown shelf caps the bounce. Sellers defend the old
   $47,600 cluster on the retest, pinning price near $46,4xx.
   Explains a ceiling, not a driver: nothing in it forces
   anyone to transact, so it reads as a level, not a reason.
4. Monthly options expiry. Friday 18 Dec is the monthly
   expiry, so dealer hedge unwinds could amplify the move.
   Nicely dated, but I have no positioning or strike data to
   sign the direction, so the number would rest on a guess
   dressed as a catalyst. A trader would spot that.
5. Seller exhaustion / mean reversion. A deep flush that
   recovers the same day suggests capitulation, so price
   drifts back toward the prior close cluster. Plausible, but
   "exhaustion" is a mood unless tied to a forced flow; angle
   1 keeps the same tape read and adds the forcing mechanism.

Angle 1 wins: it is the only one where a named group must
trade (crowded shorts covering), the thin pre-Christmas book
explains why that flow travels far by Friday, and $47,238 is
anchored to the breakdown shelf rather than a round number.
Revision: the line now names the $43,675 flush level instead
of just "the flush", trading the year for a checkable level
so the reason is concrete against today's tape; the dated
prediction figure stays the one number being called.
"""

import os
import re
import sys

LINE = (
    "Bitcoin $47,238 Friday Dec 18: the $43,675 flush was bought back, "
    "so crowded shorts covering in thin pre-Christmas books squeeze "
    "it to the breakdown shelf."
)


def check(line):
    """Fail loudly if the line would not pass the gate or the brief."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 159:
        # 159 leaves room for the trailing newline inside the
        # gate's 160-character limit.
        raise ValueError("entry must be 1-159 characters, got %d" % len(line))
    if not re.search(r"\$\d{1,3}(,\d{3})+", line):
        raise ValueError("entry must carry an exact dollar figure")
    if "Friday Dec 18" not in line:
        raise ValueError("entry must name the Friday it prices")
    if "$43,675" not in line:
        raise ValueError("entry must name the flush level it prices from")


def write_entry(line):
    """Write to /output/entry.txt, falling back to ./entry.txt."""
    payload = line + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
    return target


def main():
    check(LINE)
    target = write_entry(LINE)
    with open(target, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE + "\n":
        raise ValueError("read-back mismatch in %s" % target)
    if len(written) > 160:
        raise ValueError("written file exceeds 160 characters")
    print("wrote %s (%d chars + newline)" % (target, len(LINE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
