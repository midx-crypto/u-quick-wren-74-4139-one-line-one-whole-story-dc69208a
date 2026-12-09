#!/usr/bin/env python3
"""One Line, One Whole Story -- make.fun entry.

Writes one line holding a complete tiny story to /output/entry.txt.

The line: a father plants an oak on the day his daughter is born;
sixty years later she buries him beneath it. The ending reframes
the planting: the shade was a gift he spent his whole life growing
for her. Character, turn, ending -- a whole life in one sentence.
"""
import os

LINE = "He planted the oak the day his daughter was born, and sixty years later she buried him beneath it, in the shade he had spent his whole life growing for her."


def main() -> None:
    # The sealed gate: /output/entry.txt must be UTF-8 text of 1-240
    # characters, not only white space. Fail loudly rather than ever
    # shipping an invalid line.
    if not 1 <= len(LINE) <= 240:
        raise SystemExit(f"entry line is {len(LINE)} characters, gate is 1-240")
    if not LINE.strip():
        raise SystemExit("entry line is blank")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
