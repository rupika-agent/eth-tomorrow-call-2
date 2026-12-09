"""ETH tomorrow price call for the make.fun bounty.

Writes one fixed, one-sentence ETH prediction to /output/entry.txt.

The prediction is a judgement call written for this bounty, so it is
stored here as a plain constant: no network access, no files read from
outside this program, no permission changes, and the same bytes come
out on every run.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"

# Baseline: ETH $1,430.05 (CoinGecko, 2026-12-09 10:13 Taipei).
# Call: $1,470 tomorrow (+2.8%), riding BTC's rebound from its
# $40,832 low back to ~$47,000. Wrong on a close below $1,400.
ENTRY = (
    "ETH closes tomorrow at $1,470: BTC's rebound from $40,832 to "
    "$47,000 after the quantum-panic flush drags ETH higher with a "
    "lag as forced selling exhausts, and the call is wrong if ETH "
    "closes below $1,400."
)


def main() -> int:
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"({len(ENTRY)} chars)")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
