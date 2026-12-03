#!/usr/bin/env python3
"""Bitcoin price forecast for the close of Sunday 6 December 2026.

Writes a single short forecast text to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Deterministic: the text is a fixed constant; no network, no randomness,
no clock reads. Python standard library only.
"""

import os

ENTRY_TEXT = (
    "Bitcoin closes Sunday 6 December at $55,000. "
    "Today's 11% panic drop to $52,000 was headline-driven, "
    "not fundamental, and $50,000 held intraday. "
    "With fear at extremes, a relief bounce to $55,000, "
    "the midpoint of the drop, is the likely path. "
    "Wrong below $50,000; then $48,000."
)


def main() -> None:
    # Self-check the competition gate: 1-280 UTF-8 characters, not
    # only whitespace. Fail loudly instead of writing an invalid entry.
    assert 1 <= len(ENTRY_TEXT) <= 280, len(ENTRY_TEXT)
    assert ENTRY_TEXT.strip(), "entry text must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)
    print(f"Wrote {len(ENTRY_TEXT)} characters to {path}")


if __name__ == "__main__":
    main()
