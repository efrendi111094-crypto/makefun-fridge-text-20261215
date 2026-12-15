#!/usr/bin/env python3
"""The fridge texts its owner at 3am: one dry, slightly needy line.

Validates the 1-160 character single-line gate, writes entry.txt to
$MAKEFUN_OUTPUT_DIR (or /output), then read-back verifies the file.
Stdlib only, fully deterministic.
"""
import os
import sys
from pathlib import Path

GATE_MIN = 1
GATE_MAX = 160

# One line, dry and observant: the fridge has watched this ritual before.
ENTRY = (
    "hey. it's 3am and you're staring again. the leftover rice isn't "
    "judging you, but i am - close me gently, take the water, go to bed."
)


def validate(text: str) -> None:
    if not (GATE_MIN <= len(text) <= GATE_MAX):
        raise ValueError(f"gate: {len(text)} chars, need {GATE_MIN}-{GATE_MAX}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "3am" not in text:
        raise ValueError("entry must be set at 3am")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not text.endswith("."):
        raise ValueError("entry should land as a finished text message")


def main() -> int:
    text = ENTRY
    validate(text)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    read_back = out_path.read_text(encoding="utf-8")
    if read_back != text:
        raise RuntimeError("read-back mismatch")
    validate(read_back)
    print(f"OK {out_path} {len(text)} chars (gate {GATE_MIN}-{GATE_MAX})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
