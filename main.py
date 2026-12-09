#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins -- entry program.

Writes a single sharp ETH call (1-2 sentences, at most 240 characters)
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output), chmod 0644.
Deterministic: the program produces the identical line on every run.

Grounding (2026-12-09, researched before writing):
- ETH ~$1,433, 24h range $1,407-$1,467, down ~1.4% on the day.
- ETH bounced ~15% off its weekend low of $1,247, then was rejected
  at $1,500 on Monday 2026-12-07.
- The Federal Reserve announces its rate decision today, 2026-12-09,
  at 2pm ET; markets price ~95% odds of a 25bp hike to 4.00%-4.25%.
  A hike tightens liquidity -- the headwind behind this call.
"""

import os

CALL = (
    "ETH falls tomorrow: the Fed's 25bp hike to 4.00-4.25% at 2pm ET "
    "today tightens liquidity and unwinds ETH's bounce from $1,247. "
    "Invalidated if ETH trades above $1,500."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CALL)
    os.chmod(path, 0o644)
    print(CALL)


if __name__ == "__main__":
    main()
