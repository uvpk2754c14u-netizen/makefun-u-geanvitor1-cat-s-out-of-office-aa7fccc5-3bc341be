#!/usr/bin/env python3
"""MakeFun competition entry program.

Writes the exact ANSWER as UTF-8 to /output/entry.txt with no trailing newline.
Accepts an optional output path argument for testing.
"""

import sys

ANSWER = "Auto-reply: my human is on vacation, so I am in charge now. All meetings are cancelled, the sunbeam is booked until 3, and your email has been knocked off the desk."


def main():
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ANSWER)


if __name__ == "__main__":
    main()