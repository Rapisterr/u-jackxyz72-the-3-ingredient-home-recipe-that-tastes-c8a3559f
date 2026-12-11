#!/usr/bin/env python3
"""make.fun entry: The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (<=160 chars): a 3-ingredient chocolate-espresso mousse
whose trick is folding espresso into the chocolate before the cream.
Pure stdlib; deterministic output.
"""

import os

LINE = (
    # The trick: espresso folded into the melted chocolate first, so the
    # mousse tastes like a Parisian café dessert, not just chocolate cream.
    "Melt dark chocolate with espresso, fold into whipped cream, chill: "
    "3-ingredient mousse that tastes like a Parisian café dessert."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "line must be 1-160 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
