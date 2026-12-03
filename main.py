#!/usr/bin/env python3
"""make.fun bounty entry: One-Star Review, Written by the Cat.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, no network calls, deterministic output.
"""
import os
from pathlib import Path

ENTRY = '1/5 stars. The new cat bed is far too scratchy, and my human only refilled my food bowl twice today. Unacceptable.'

# The sealed scorer requires /output/entry.txt to be 1-130 characters.
MAX_CHARS = 130


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    out_path.write_text(text, encoding="utf-8")
    print(f"Wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
