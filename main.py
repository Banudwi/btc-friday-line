"""Under the High — make.fun Bitcoin next-Friday one-line call.

Draft gate (forecast lessons):
- One exact dollar figure for Friday, checkable against the print.
- Arithmetic on the page: spot $47,712 (13 Dec 2026, 10:56 UTC)
  plus 0.7 x $1,000 of ETF-bid recovery gives $48,412.
- Pinned under a named level: Dec. 13's $48,610 intraday high.
- Two signal families: flows (Friday's $197.2m spot-ETF outflow
  after a $571.3m weekly inflow ended six outflow weeks) and
  price structure (the cap at the dated high).
- No range, no hedging both ways, no promised gains.
"""

import os

ENTRY = (
    "BTC closes Friday at $48,412: $47,712 + 0.7×$1,000 ETF-bid "
    "recovery, capped under Dec. 13's $48,610 high after Friday's "
    "$197.2m ETF outflow."
)


def validate_entry(entry, max_chars):
    """Check the bounty gate: one line, 1..max_chars characters."""
    if not 1 <= len(entry) <= max_chars:
        raise ValueError(f"entry length {len(entry)} outside 1..{max_chars}")
    if "\n" in entry:
        raise ValueError("entry must be one line")
    if "$" not in entry:
        raise ValueError("entry must name a dollar figure")


def main():
    validate_entry(ENTRY, 160)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
