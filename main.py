"""Entry for Funniest One-Line World Prediction for 2030.

Writes the single prediction line to /output/entry.txt.
Gate: UTF-8, 1-180 characters, English, SFW, one eerily plausible
prediction about everyday life in 2030.
Angle: skip the saturated smart-appliance/agent trope; instead price
the universally hated wedding "maybe" RSVP and make the refund hinge
on the seating-chart punishment everyone already understands.
"""

import os

LINE = (
    'In 2030, wedding RSVPs will charge $12 for "maybe," '
    "refundable only if you agree to sit beside the uncle "
    "nobody else would take."
)


def main() -> None:
    # Verified final line is 128 chars, comfortably inside the gate.
    # Self-check against the gate before writing anything.
    assert 1 <= len(LINE) <= 180, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
