"""Entry for Funniest One-Line World Prediction for 2030.

Writes the single prediction line to /output/entry.txt.
Gate: UTF-8, 1-180 characters, English, SFW, one eerily plausible
prediction about everyday life in 2030.

Angle: iteration three abandons social-obligation jokes (wedding RSVP,
family group chat) for a concrete mundane institution. Grocery loyalty
tracking already knows what you bought; by 2030 the receipt plausibly
knows what you almost bought, and files your indecision under a bland
bureaucratic label. The eeriness is that every part of this exists today:
shelf cameras, loyalty accounts, and itemised digital receipts.
"""

import os

LINE = (
    "By 2030, grocery receipts will name the aisle where you "
    "hesitated longest, and anything you picked up and put back "
    "will be listed as 'decision pending.'"
)


def main() -> None:
    # Final line is 152 characters, comfortably inside the gate.
    assert 1 <= len(LINE) <= 180, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
