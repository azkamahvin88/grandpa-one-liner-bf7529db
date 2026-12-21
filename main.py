"""Grandpa's Funniest One-Liner entry.

Writes exactly one UTF-8 line (1-200 characters) to /output/entry.txt.
Deterministic, no network, no input.
"""

import os

# Polished per STUDY.md: grandpa shorthand ("your birthday twenty"), the
# "Congratulations" misdirection beat, and the punch on the final word.
LINE = (
    "I tucked your birthday twenty inside a book for safekeeping. "
    "Congratulations — you now own a twenty-dollar bookmark."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
