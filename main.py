"""Empty Mug, 3 PM: one text, 160 characters.

Writes the mug's afternoon-refill text to /output/entry.txt.
Version 4: a dry streak, and somebody else's latte.
"""

import os

TEXT = (
    "3pm. mug. we're on a five-hour dry streak and you just liked "
    "a photo of someone else's latte. refill me and i'll pretend "
    "i didn't see it."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
