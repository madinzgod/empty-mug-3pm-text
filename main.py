"""Empty Mug, 3 PM: one text, 160 characters.

Writes the mug's afternoon-refill text to /output/entry.txt.
Version 6 (final): lift, peer, sigh, put down empty. Four times.
"""

import os

TEXT = (
    "3pm. your mug. lift, peer, sigh, put me down empty — four "
    "times. coffee, please: this isn't a refill routine, it's "
    "disappointment rehearsal."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
