#!/usr/bin/env python3
"""Write one half-asleep line said to an alarm clock to /output/entry.txt."""

import os

LINE = (
    "shh, nine minutes, I'll skip breakfast, shower in three, "
    "tomorrow-me's in bed by nine, he agreed, don't wake him to check"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-empty line"

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

    print(LINE)
    print(f"({len(LINE)} characters, written to {out_path})")


if __name__ == "__main__":
    main()
