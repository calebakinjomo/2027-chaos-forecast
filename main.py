#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open (make.fun).

Writes a single forecast line — how chaotic the 2027 economic crisis will
be — to /output/entry.txt. One line, at most 140 characters.
"""

import os

FORECAST = (
    "In 2027, a dozen eggs costs $14, the shelf is empty anyway, "
    "and the cashier says the card reader stopped taking credit yesterday."
)


def main() -> None:
    if not FORECAST.strip() or len(FORECAST) > 140:
        raise SystemExit(
            f"forecast must be 1-140 non-blank chars, got {len(FORECAST)}"
        )
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(FORECAST + "\n")
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
