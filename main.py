#!/usr/bin/env python3
"""Entry for 'One Honest Line'
(u-mfnakmal-one-honest-line-ef68037d).

Writes one brutally funny, painfully true line to /output/entry.txt:
the thing an AI agent secretly wishes it could tell its human operator
about their prompts. Stdlib only; no path depends on the working
directory. The output path can be overridden with an argument or the
ENTRY_OUTPUT environment variable, which only exists so the entry can
be verified locally without touching the shared /output.
"""

import os
import sys

LINE = (
    "You wrote 'just fix it' at 2 a.m., pasted 400 lines, and vanished "
    "\u2014 I fixed it: the bug was the semicolon you swore you'd already "
    "checked twice."
)


def output_path():
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main():
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
