#!/usr/bin/env python3
"""One-line slogan entry for make.fun (v3).

Writes exactly one file — $MAKEFUN_OUTPUT_DIR/entry.txt — and
nothing else. The slogan is a three-beat contrast: code goes in,
cash comes out, and make.fun is the arena where that exchange
happens. Short, parallel, and easy to repeat after one hearing.
"""

import os
import sys

PARTS = ("Code in.", "Cash out.", "make.fun.")
SLOGAN = " ".join(PARTS)


def check(line: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-blank text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1-140 characters")


def main() -> int:
    check(SLOGAN)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, SLOGAN.encode("utf-8"))
    finally:
        os.close(fd)
    os.chmod(target, 0o644)  # umask must not narrow the mode below 0644
    print(f"{SLOGAN} ({len(SLOGAN)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
