#!/usr/bin/env python3
"""Entry for make.fun bounty u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106.

Writes the champion one-line excuse to /output/entry.txt.
The text was chosen by an internal pairwise tournament over 16 candidate
lines, judged against the published judge brief in weight order.
"""

import os

ENTRY = "I was 98% done for six hours. The last 2% filed a complaint and unionised."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
