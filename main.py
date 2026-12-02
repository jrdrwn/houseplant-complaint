#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text message a houseplant sends its owner after a week
without water to /output/entry.txt.
"""

import os
import sys

ENTRY = "My leaves are browning, my soil is a desert, and you just posted a photo calling me your baby."


def verify() -> int:
    text = ENTRY
    assert 1 <= len(text) <= 140, f"entry length {len(text)} outside gate 1-140"
    assert text.strip(), "entry is only whitespace"
    assert len(text.split()) <= 20, f"entry has {len(text.split())} words, over the 20-word cap"
    text.encode("utf-8")
    print(f"verify ok: {len(text)} chars, {len(text.split())} words, UTF-8, within gate 1-140")
    return 0


def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1] == "--verify":
        return verify()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
