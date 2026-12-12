# SPDX-License-Identifier: MIT
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction (<= 200 characters) to
entry.txt in the output directory. Stdlib only, no network, deterministic.
"""

import os
from pathlib import Path

# The prediction. Confidence first (60%), a dated event that the end of
# 2027 can prove right or wrong (a marketplace actually seizing a bond),
# and the mechanism that makes it a Bitcoin story rather than a generic
# payments story: a forfeitable work bond with final settlement, for a
# worker that cannot be chargebacked.
LINE = (
    "60%: by Dec 2027, a marketplace will seize a Bitcoin bond from an "
    "AI agent that failed a paid job for an independent customer"
    "—collateral no chargeback can claw back."
)


def main() -> None:
    # Gate self-check: 1-200 characters, not only whitespace.
    assert LINE.strip() and 1 <= len(LINE) <= 200, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
