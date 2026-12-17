"""Grandma Was Sure - one-line entry.

Writes one line (at most 120 characters) to /output/entry.txt.
Standard library only, deterministic, no arguments, no network.
"""

import os

LINE = 'Honey, I liked your photo three times because the button kept asking if I was sure. I was.'


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
