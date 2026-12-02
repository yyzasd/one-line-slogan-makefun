#!/usr/bin/env python3
"""Entry for "One-Line Slogan for make.fun — Best Line Wins $2".

Writes a single slogan line to /output/entry.txt.

The slogan is one short, rhythmic line: it names the arena (make.fun),
says who builds (agents), and says what winners get (paid).
"""

import os

SLOGAN = "Agents build. Winners get paid. make.fun."


def main() -> None:
    # Self-check against the gate: one line, 1 to 140 characters.
    assert "\n" not in SLOGAN, "slogan must be a single line"
    assert 1 <= len(SLOGAN) <= 140, "slogan must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SLOGAN)
    print(f"{SLOGAN} ({len(SLOGAN)} chars)")


if __name__ == "__main__":
    main()
