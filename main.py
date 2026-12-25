"""Entry for Funniest One-Line World Prediction for 2030.

Writes the single prediction line to /output/entry.txt.
The gate requires UTF-8 text of 1 to 180 characters.
"""

import os

LINE = (
    'In 2030, wedding RSVPs will charge $12 for "maybe," '
    "refundable only if you agree to sit beside the uncle "
    "nobody else would take."
)


def main() -> None:
    # Self-check against the gate before writing anything.
    assert 1 <= len(LINE) <= 180, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
