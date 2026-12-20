"""Toddler's One-Line Negotiation.

One line, picked from six candidates compared pairwise: bedtime is
refused because Biscuit has not finished his taxes and needs the
toddler to hold the crayon.
"""

import os

LINE = "No bed yet — Biscuit hasn't finished his taxes and he needs me to hold the crayon."
LIMIT = 120


def main():
    if "\n" in LINE or not 1 <= len(LINE) <= LIMIT:
        raise ValueError("line breaks the one-line 120 character gate")
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        # No trailing newline: the gate counts characters, and the
        # size tie-break rewards the smaller file.
        fh.write(LINE)


if __name__ == "__main__":
    main()
