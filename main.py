"""Funniest late-to-work excuse, one line, written to /output/entry.txt."""

import os

PARTS = [
    "Sorry I'm late: the office elevator recognised my Monday face",
    "and took me straight to HR for a wellness check.",
]


def main():
    line = " ".join(PARTS)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
