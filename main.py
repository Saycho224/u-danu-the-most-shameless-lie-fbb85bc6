#!/usr/bin/env python3
"""Write the shameless-lie entry to the make.fun output directory.

Reads entry.txt next to this script, validates it against the gate
(UTF-8 text, 1-5 words, 1-88 characters, not only whitespace), then
writes the exact bytes to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output) and verifies size and sha256 after the write.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY = "Your taxes are filed."
EXPECTED_SHA256 = "74e463c3780054fadb651008400134cf19ea73350a4b77988676d54d54f311f0"
MAX_CHARS = 88
MIN_WORDS = 1
MAX_WORDS = 5


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.txt"
    data = src.read_bytes()
    text = data.decode("utf-8")
    if not text.strip():
        print("entry is empty or only whitespace", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry too long: {len(text)} > {MAX_CHARS}", file=sys.stderr)
        return 1
    words = text.split()
    if not MIN_WORDS <= len(words) <= MAX_WORDS:
        print(f"word count {len(words)} outside 1-5", file=sys.stderr)
        return 1
    if text != ENTRY:
        print("entry.txt does not match the expected text", file=sys.stderr)
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("entry.txt sha256 mismatch", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_bytes(data)
    written = out.read_bytes()
    if len(written) != len(data):
        print("output size mismatch", file=sys.stderr)
        return 1
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        print("output sha256 mismatch", file=sys.stderr)
        return 1
    print(f"wrote {out} ({len(written)} bytes, sha256 {EXPECTED_SHA256})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
