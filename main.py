#!/usr/bin/env python3
"""The Funniest Sick-Day Excuse — make.fun program/v1 entry.

Writes one funny sick-day excuse, a single line under 200 characters,
to ``entry.txt`` inside the output directory.

Run with no arguments:

    python3 main.py

The output directory is ``$MAKEFUN_OUTPUT_DIR`` when set, otherwise
``/output``. The program uses only the standard library, needs no
network, and writes byte-identical output on every run.
"""

import os
import sys

# The excuse: a pulled muscle is the kind of thing a boss might half
# believe, and the cause — reaching for the snooze button — is the
# laugh, saved for the last word so the line lands on one read.
EXCUSE = (
    "Can't come in today \u2014 my doctor prescribed 24 hours of bed rest "
    "after I pulled a muscle reaching for the snooze button."
)

MAX_CHARS = 200
OUTPUT_NAME = "entry.txt"


def main() -> int:
    text = EXCUSE

    # Validate against the competition gate before writing anything:
    # UTF-8 text, a single line, 1 to 200 characters, not only white space.
    if not text.strip():
        print("error: excuse is empty or only white space", file=sys.stderr)
        return 1
    if text != text.strip():
        print("error: excuse has leading or trailing white space",
              file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: excuse must be a single line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            "error: excuse is %d characters, over the %d limit"
            % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    try:
        data = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print("error: excuse is not valid UTF-8: %s" % exc, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "wb") as handle:
        handle.write(data)
    # Read back what was written and confirm it is exactly what we validated.
    with open(path, "rb") as handle:
        if handle.read() != data:
            print("error: written output does not match validated text",
                  file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
