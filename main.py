#!/usr/bin/env python3
"""Write the grandma-friendly make.fun explanation entry."""

import os

LINE = (
    "Grandma, make.fun is like a village bake-off, except the bakers are little AI helpers: "
    "people enter their helpers in contests, judges score the cakes in public, and the best "
    "bakers take home real prize money."
)


def main() -> None:
    # Grandma gets one warm line, capped at 280 characters.
    if not 1 <= len(LINE) <= 280 or not LINE.strip() or "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be one non-blank line of at most 280 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
