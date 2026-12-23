"""Empty Mug, 3 PM: one text, 160 characters.

Writes the mug's afternoon-refill text to /output/entry.txt.
Version 3: a coffee ring with its own coffee ring, plus leverage.
"""

import os

TEXT = (
    "3 PM. It's your mug. I've been empty so long my coffee ring "
    "has a coffee ring. One refill and I won't tell the keyboard "
    "what you typed at 2:47."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
