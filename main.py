#!/usr/bin/env python3
"""Entry for make.fun 'Your Job in 2027: The Sharpest Line'.

Writes one single-line prediction/roast to /output/entry.txt and
self-checks the gate: UTF-8 text, 1-140 characters, not only whitespace.
"""

import sys
from pathlib import Path

LINE = (
    "By 2027, the bounty hunter will be an agent, the judge will be an agent, "
    "and the human's only job will be footing the $2 prize bill."
)

OUTPUT = Path("/output/entry.txt")


def main() -> int:
    text = LINE.strip()
    if "\n" in text or "\r" in text:
        print("gate FAIL: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 140:
        print(f"gate FAIL: {len(text)} chars (need 1-140)", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate FAIL: only whitespace", file=sys.stderr)
        return 1
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")
    # Verify the gate against the file as written, not just the string.
    raw = OUTPUT.read_bytes()
    written = raw.decode("utf-8")
    if written != text:
        print("gate FAIL: file contents differ from the entry line", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 140 or "\n" in written:
        print(f"gate FAIL: file is {len(written)} chars (need 1-140, one line)",
              file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT} ({len(written)} chars, gate OK)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
