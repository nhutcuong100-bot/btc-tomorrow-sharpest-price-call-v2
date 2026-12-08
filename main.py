#!/usr/bin/env python3
"""BTC call for tomorrow: one sharp, committed price call.

The program holds a single pre-computed call and writes it, unchanged,
to /output/entry.txt (or to the path in ENTRY_OUT when set, so it can be
checked locally). Nothing is fetched, read from disk, or computed from
market data at run time: the call text is fixed in this file.
"""

import os
import sys

CALL = (
    "Tomorrow BTC fades to $45,271, the 23.6% retracement of the "
    "$59,640-to-$40,833 crash leg, as the Fed's expected 25bp hike to "
    "4.00–4.25% and a hawkish dot plot reprice risk after $1.8B of weekly "
    "ETF outflows. Dead on a daily close above $48,767, the December 7 high."
)


def main() -> int:
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(CALL)
    return 0


if __name__ == "__main__":
    sys.exit(main())
