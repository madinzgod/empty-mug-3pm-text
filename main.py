"""Empty Mug, 3 PM: one text, 160 characters.

Writes the mug's afternoon-refill text to /output/entry.txt.
Version 5 (final): picked up, remembered, put down. Four times.
"""

import os

TEXT = (
    "hi. mug. 3pm. you picked me up, remembered i'm empty, put me "
    "down. four times. that's not thirst, that's a refill with "
    "extra steps."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
