"""Empty Mug, 3 PM: one text, 160 characters.

Writes the mug's afternoon-refill text to /output/entry.txt.
Version 2: staring stopped working, the sun moved in.
"""

import os

TEXT = (
    "It's 3 PM and your mug is texting because staring stopped "
    "working at noon. I'm so empty the afternoon sun is using me "
    "as a sundial. Refill?"
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
