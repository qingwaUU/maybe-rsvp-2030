"""Entry for Funniest One-Line World Prediction for 2030.

Writes the single prediction line to /output/entry.txt.
Gate: UTF-8, 1-180 characters, English, SFW, one eerily plausible
prediction about everyday life in 2030.
Angle: iteration two drops the wedding-fee idea entirely. The new
joke is pure family dynamics: leaving the group chat is futile
because mother restores you faster than the app can announce it.
"""

import os

LINE = (
    "By 2030, anyone who leaves the family group chat will be "
    "added back by their mother before the \"left the group\" "
    "message finishes loading."
)


def main() -> None:
    # Verified final line is 137 chars, comfortably inside the gate.
    assert 1 <= len(LINE) <= 180, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
