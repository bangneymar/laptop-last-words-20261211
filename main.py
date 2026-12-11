#!/usr/bin/env python3
"""Write the winning one-liner to entry.txt.

The line is the funniest last thing a laptop says as it dies at 1% battery
with a flickering screen: a farewell to its 47 Chrome tabs, including the
one playing music nobody can find.
"""

import os

LINE = "Tell the 47 Chrome tabs I loved them. All of them. Even the one playing music I can't find."


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    _ = input_dir  # No input data for this task; the line is self-contained.
    def entry_path():
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        os.makedirs(output_dir, exist_ok=True)
        return os.path.join(output_dir, "entry.txt")

    if not 1 <= len(LINE) <= 120 or not LINE.strip():
        raise ValueError("entry line must be 1-120 non-blank characters")
    with open(entry_path(), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
