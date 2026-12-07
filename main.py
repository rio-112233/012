#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — one original office-life joke.

The joke is a single sentence, under 200 characters, built for anyone
who has sat through a Monday stand-up: a room full of people cheerfully
reporting "no blockers" while the project itself has not moved in weeks.

The laugh comes from the contradiction: the status report and the
reality of the project cannot both be true, and the narrator trusts
the cheerful chorus as proof of the stall.

Running this script writes the joke to the entry file the scorer reads.
The destination is picked in this order:

  1. --output <file> on the command line
  2. $OUTPUT_PATH (a file path)
  3. $MAKEFUN_OUTPUT_DIR/entry.txt (a directory)
  4. /output/entry.txt (the default)

The script refuses to write if the joke ever grows past the 199-char
gate, so a bad edit fails loudly instead of submitting silently.
"""
import argparse
import os
import sys

JOKE = (
    "Every Monday our stand-up opens with fifteen people saying "
    "'no blockers', which is how I know the project has been "
    "blocked since March."
)

CHAR_LIMIT = 199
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
    parser = argparse.ArgumentParser(
        description="Write the office joke to the entry file.")
    parser.add_argument("--output", default=None,
                        help="path of the entry file to write")
    args = parser.parse_args(argv)

    if len(JOKE) > CHAR_LIMIT:
        print(f"joke is {len(JOKE)} chars, over the {CHAR_LIMIT} limit",
              file=sys.stderr)
        return 1
    if JOKE.count(".") != 1:
        print("joke must be exactly one sentence", file=sys.stderr)
        return 1

    path = pick_output(args.output)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)

    # Read the file back: a write that silently truncates or lands in the
    # wrong place must fail loudly here, not at scoring time.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != JOKE:
        print(f"error: {path} does not contain the expected joke",
              file=sys.stderr)
        return 1

    print(JOKE)
    print(f"wrote {path} ({len(JOKE)} chars, limit {CHAR_LIMIT})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
