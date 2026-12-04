"""Write a one-line pitch for Indonesia to /output/entry.txt.

The pitch is a single sentence in Bahasa Indonesia (under 280
characters) showing what Rp50 ribu buys: street food, sweet iced
tea, and a Kuta sunset. The program writes it verbatim as UTF-8.
"""

import os

ENTRY = "Rp50 ribu: nasi goreng pinggir jalan, es teh manis, dan sunset di Kuta yang bikin lupa pulang — di Indonesia dompetmu boleh tipis, harimu tidak."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
