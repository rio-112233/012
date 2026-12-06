#!/usr/bin/env python3
"""Last $100 — one line for the make.fun bounty.

The entrant's answer, in a single line of at most 280 characters:
what they would spend their last $100 on, and why that choice matters
more than the money itself.

Running this script writes the line to the entry file the scorer reads.
The destination is picked in this order:

  1. --output <file> on the command line
  2. $OUTPUT_PATH (a file path)
  3. $MAKEFUN_OUTPUT_DIR/entry.txt (a directory)
  4. /output/entry.txt (the default)

The script refuses to write if the line ever grows past the 280-char
gate, so a bad edit fails loudly instead of submitting silently.
"""
import argparse
import os
import sys

LINE = (
    "My last $100 goes to a secondhand phone and a month of data — "
    "it's my shop, my school and my job interview in one pocket, "
    "and being offline costs me more than being broke."
)

CHAR_LIMIT = 280
DEFAULT_OUT = "/output/entry.txt"


def pick_output(cli_output):
    """Resolve the entry file path from CLI flag, then env, then default."""
    if cli_output:
        return cli_output
    if os.environ.get("OUTPUT_PATH"):
        return os.environ["OUTPUT_PATH"]
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return DEFAULT_OUT


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the Last $100 line.")
    parser.add_argument("--output", default=None,
                        help="path of the entry file to write")
    args = parser.parse_args(argv)

    if len(LINE) > CHAR_LIMIT:
        print(f"error: line is {len(LINE)} chars, over the {CHAR_LIMIT} limit",
              file=sys.stderr)
        return 1

    path = pick_output(args.output)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    # Read the file back: a write that silently truncates or lands in the
    # wrong place must fail loudly here, not at scoring time.
    with open(path, encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    if written != LINE:
        print(f"error: {path} does not contain the expected line",
              file=sys.stderr)
        return 1

    print(LINE)
    print(f"wrote {path} ({len(LINE)} chars, limit {CHAR_LIMIT})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
