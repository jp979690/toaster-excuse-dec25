#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast

The toaster pleads: set to dark since 2019, crumb tray never cleaned.
"""
import os

TEXT = "In my defense, you set me to 'dark' in 2019, never cleaned my crumb tray, and that bread was already plotting something. I just finished its story."
assert len(TEXT) + 1 <= 160


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-25: re-ran locally, output verified.
