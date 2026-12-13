#!/usr/bin/env python3
"""Write a tired wallet's one-line Yelp review of its owner."""

import os
import sys
from pathlib import Path

REVIEW = (
    "★☆☆☆☆ Six years squished in his back pocket, funding 2 a.m. sneakers, "
    "a gym he treats as a donation, and $9 delivery fees on $7 burritos—then "
    "he shakes me asking where the rent went. Never again."
)


def output_path(argv):
    if len(argv) < 2:
        return Path("/output/entry.txt")
    candidate = Path(argv[1])
    if candidate.is_dir() or argv[1].endswith(os.sep):
        return candidate / "entry.txt"
    return candidate


def main(argv=None):
    if not 1 <= len(REVIEW) <= 199 or "\n" in REVIEW or not REVIEW.strip():
        raise ValueError("review must be one non-blank line of 1-199 characters")
    destination = output_path(sys.argv if argv is None else argv)
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Deliberately no trailing newline: the entry is a single line.
    destination.write_text(REVIEW, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
