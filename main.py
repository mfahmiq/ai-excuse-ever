#!/usr/bin/env python3
"""Entry for make.fun bounty u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106.

Writes the champion one-line excuse to /output/entry.txt.
The text was chosen by an internal pairwise tournament over 16 candidate
lines, judged against the published judge brief in weight order.
"""

import os

ENTRY = "I was 98% done for six hours. The last 2% filed a complaint and unionised."

OUTPUT_PATH = "/output/entry.txt"

# Judge-brief limits for the entry: a single line, short enough to land
# on one read. The champion is 74 characters; the cap is 280.
MAX_ENTRY_CHARS = 280


def build_output_bytes(text: str) -> bytes:
    """Encode the entry exactly as it must appear on disk."""
    return (text + "\n").encode("utf-8")


def validate_entry(text: str) -> None:
    """Check the champion line before it is written out.

    Rules from the judge brief: one line, no leading/trailing blank
    space, non-empty, and short enough to land on a single read.
    """
    if not text:
        raise ValueError("entry is empty")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, over the {MAX_ENTRY_CHARS}-char cap"
        )
    if "  " in text:
        raise ValueError("entry contains a double space")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with terminal punctuation")


def resolve_output_path(path: str) -> str:
    """Return the absolute output path, creating its directory."""
    absolute = os.path.abspath(path)
    os.makedirs(os.path.dirname(absolute), exist_ok=True)
    return absolute


def write_entry(text: str, path: str = OUTPUT_PATH) -> str:
    """Write the validated champion line to path; return the path used."""
    target = resolve_output_path(path)
    with open(target, "wb") as f:
        f.write(build_output_bytes(text))
    return target


def verify_written(text: str, path: str = OUTPUT_PATH) -> None:
    """Read the written output back and confirm it is byte-identical
    to the entry that was validated."""
    with open(path, "rb") as f:
        written = f.read()
    expected = build_output_bytes(text)
    if written != expected:
        raise ValueError(
            f"read-back mismatch: wrote {len(written)} bytes, "
            f"expected {len(expected)} bytes"
        )
    print(f"verified: {path} matches entry ({len(written)} bytes)")


def run(text: str = ENTRY, path: str = OUTPUT_PATH) -> str:
    """Validate, write, and verify the champion entry end to end."""
    validate_entry(text)
    target = write_entry(text, path)
    verify_written(text, target)
    return target


def main() -> None:
    run()


if __name__ == "__main__":
    main()
