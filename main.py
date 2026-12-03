#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — writes one horoscope line to entry.txt.

Stdlib only. Deterministic: the line is a constant.
"""

import os

LINE = "Next week Mercury enters your seed phrase: you'll refresh the chart at 3am, sell the bottom, call it research. Again."


def main() -> None:
    # Gate: entry must be a non-empty line of 1-140 chars.
    line = LINE.strip()
    if not line or len(line) > 140:
        raise ValueError(f"entry line must be 1-140 chars, got {len(line)}")
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
