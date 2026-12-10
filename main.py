"""The Phone Panics First — make.fun entry.

Writes the exact one-line entry text to /output/entry.txt
with no trailing newline, then verifies it by reading it back.
Standard library only.
"""

import os
import sys

ENTRY = (
    "I'm in your hand. I'm IN your hand. "
    "Stop patting your pockets like I owe you money."
)
EXPECTED_LENGTH = 83
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Check the entry is exactly as specified before writing.

    Raises ValueError on any mismatch, so a bad entry can never
    reach /output/entry.txt.
    """
    if len(text) != EXPECTED_LENGTH:
        raise ValueError(
            f"entry length is {len(text)}, expected {EXPECTED_LENGTH}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no newline")
    if not text.isascii():
        raise ValueError("entry must be plain ASCII")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")


def main():
    validate(ENTRY)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    data = ENTRY.encode("ascii")
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(data)

    # Read-back verification: bytes on disk must match exactly,
    # including the absence of a trailing newline.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != data:
        raise RuntimeError(
            f"read-back mismatch: wrote {len(data)} bytes, "
            f"read {len(written)} bytes"
        )
    validate(written.decode("ascii"))

    print(f"Wrote {len(written)} bytes to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
