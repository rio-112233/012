#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun entry.

Writes one line (<=280 chars) to /output/entry.txt: exactly what the
entrant would spend their last $100 on and why.
"""
import os

LINE = (
    "My last $100 goes to a secondhand phone and a month of data — "
    "it's my shop, my school and my job interview in one pocket, "
    "and being offline costs me more than being broke."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_PATH", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"chars: {len(LINE)} (limit 280)")


if __name__ == "__main__":
    main()
