#!/usr/bin/env python3
"""Write the one-line entry for the laptop-dying bounty."""

import os

ENTRY = '"Tell my charger I loved her," my laptop whispered at 1%, then died before I could ask about the unsaved document.'
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def verify() -> None:
    """Re-read the output and confirm it matches the entry exactly."""
    with open(OUTPUT_PATH, "rb") as f:
        data = f.read()
    expected = (ENTRY + "\n").encode("utf-8")
    if data != expected:
        raise SystemExit(
            f"verification failed: expected {expected!r}, got {data!r}"
        )
    # Gate check: the line itself (without the newline) is 1-120 chars.
    if not 1 <= len(ENTRY) <= 120:
        raise SystemExit(f"entry length {len(ENTRY)} is outside 1-120")
    mode = os.stat(OUTPUT_PATH).st_mode & 0o777
    if mode != 0o644:
        raise SystemExit(f"verification failed: mode is {oct(mode)}, want 0o644")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    verify()
    print(f"wrote {OUTPUT_PATH}: {ENTRY}")


if __name__ == "__main__":
    main()
