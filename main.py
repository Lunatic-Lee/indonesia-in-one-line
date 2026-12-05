#!/usr/bin/env python3
"""Entry program for the make.fun contest 'Indonesia in One Line'.

Writes the contest entry line, verbatim, to /output/entry.txt.
Pure Python 3 standard library, no third-party dependencies.
"""

import os

ENTRY = "Rp50 ribu: nasi goreng pinggir jalan, es teh manis, dan sunset di Kuta yang bikin lupa pulang — di Indonesia dompetmu boleh tipis, harimu tidak."

# Entry must be a single line of 1-280 characters (contest limit).
assert 1 <= len(ENTRY) <= 280 and "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be a single line of 1-280 characters"


def main() -> None:
    output_path = os.path.join("/output", "entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
