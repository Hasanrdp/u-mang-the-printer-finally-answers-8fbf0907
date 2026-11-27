#!/usr/bin/env python3
"""The Printer Finally Answers — make.fun entry.

The office printer's comeback, one line, written to /output/entry.txt.
The program is deterministic: the same bytes on every run, no network,
no randomness, no input besides this file.

Entry text (94 characters, 95 bytes with the trailing newline):
    You have pressed Cancel 14 times. I have printed all 14.
    We are not the same kind of stubborn.
"""

import hashlib
import os
import sys

LINE = "You have pressed Cancel 14 times. I have printed all 14. We are not the same kind of stubborn."

# Pinned expected output: the exact bytes this program must write.
# entry.txt holds LINE plus one trailing newline.
EXPECTED_BYTES = 95
EXPECTED_SHA256 = "ddce569eadd6feca5de69188e04f45afb8d6161254b2d096706f1638bf8554d5"


def build_output() -> bytes:
    """Return the exact bytes written to entry.txt."""
    text = LINE + "\n"
    data = text.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(
            f"output is {len(data)} bytes, expected {EXPECTED_BYTES}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(
            f"output sha256 {digest} does not match pinned {EXPECTED_SHA256}"
        )
    if not (1 <= len(LINE) <= 240):
        raise SystemExit(f"line is {len(LINE)} chars, outside 1..240")
    if not LINE.strip():
        raise SystemExit("line is only whitespace")
    return data


def verify(path: str, data: bytes) -> bool:
    """Read entry.txt back and confirm it matches the pinned output."""
    with open(path, "rb") as handle:
        written = handle.read()
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        print(f"verify failed: sha256 mismatch in {path}", file=sys.stderr)
        return False
    if len(written) != EXPECTED_BYTES:
        print(
            f"verify failed: {len(written)} bytes, expected {EXPECTED_BYTES}",
            file=sys.stderr,
        )
        return False
    if written != data:
        print(f"verify failed: bytes differ in {path}", file=sys.stderr)
        return False
    return True


def main() -> int:
    data = build_output()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    if not verify(path, data):
        return 1
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
