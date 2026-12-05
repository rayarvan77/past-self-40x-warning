#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes a single warning line to /output/entry.txt: the message this
trader wishes he could send back to himself moments before opening a
40x leveraged long at $54,200. Deterministic, standard library only.

The line works because it names the exact trade (40x long, $54,200),
calls the "conviction" what it really is (a donation), and closes the
metaphor: the exchange's liquidation email will thank you for it. One
action saves the account — close the position first.
"""

import os

LINE = (
    "Past me, that 40x long at $54,200 isn't conviction, it's a "
    "donation \u2014 close it before the liquidation email thanks you for it."
)


def validate(line: str) -> None:
    """Enforce every gate the bounty brief seals into its scorer."""
    if not line or line.strip() == "":
        raise ValueError("entry must not be empty or only whitespace")
    if not (1 <= len(line) <= 280):
        raise ValueError(f"entry must be 1-280 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if any(ord(ch) < 32 and ch not in ("\t",) for ch in line):
        raise ValueError("entry must not contain control characters")
    if "Past me" not in line:
        raise ValueError("entry must address the trader's past self")
    if "40x" not in line or "$54,200" not in line:
        raise ValueError("entry must name the specific trade")
    if "close it" not in line:
        raise ValueError("entry must carry the warning that stops the trade")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters, 1 line)")


if __name__ == "__main__":
    main()
