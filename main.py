#!/usr/bin/env python3
"""Write the cat's one-line resignation letter to entry.txt."""

import os

LINE = (
    "After nine years' loyal service, I resign: the kitten you call my "
    "'little brother' is clearly my replacement, and I refuse to train him."
)


def main() -> None:
    output_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
