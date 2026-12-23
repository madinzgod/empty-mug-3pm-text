"""Empty Mug, 3 PM: one text, 160 characters.

Writes the mug's afternoon-refill text to /output/entry.txt.
Version 1: the cactus comparison.
"""

import os

TEXT = (
    "3:00 PM. Your mug. You refilled your water bottle twice and "
    "called it hydration. I'm ceramic, not a cactus. Coffee. Now. Please."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
