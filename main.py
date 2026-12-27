"""One-sentence out-of-office reply for New Year's Day.

Writes the single reply line to /output/entry.txt (or to the
directory named by MAKEFUN_OUTPUT_DIR / --output when run locally).
"""

import os
import sys

LINE = (
    "I'm out of office for New Year's Day: 2027 arrived at "
    "midnight without an appointment, demanded a tour of my "
    "inbox, and is reading your email before I do."
)


def output_dir():
    if len(sys.argv) > 2 and sys.argv[1] == "--output":
        return sys.argv[2]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
