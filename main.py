#!/usr/bin/env python3
"""The Funniest Text Your Dog Would Send You - one-line entry generator.

Writes a single line (at most 160 characters) in a dog's voice to
entry.txt inside MAKEFUN_OUTPUT_DIR (default /output).
Deterministic: the same line every run, no randomness, no network.
"""

import os
import sys

# The entry: a dog texting its owner like nothing is wrong.
# Voice notes: lowercase, unbothered, confesses a crime and its
# cover-up in one breath, reports the mailman incident as handled,
# and closes with the only demand that actually matters: cheese.
# Short declarative sentences mimic how a dog would text if it
# could: no context, no apology, total confidence throughout.
LINE = (
    "hi. it's me. your dog. i threw up on the rug but i ate it so "
    "we're good. the mailman came. i handled it. bring cheese."
)

MAX_CHARS = 160
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def validate(line):
    """Return the line if it satisfies the one-line rules, else raise."""
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, limit is %d" % (len(line), MAX_CHARS)
        )
    return line


def output_dir():
    """Resolve the output directory from the environment."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def write_entry(line, directory):
    """Write line + newline to entry.txt, creating the directory."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return path


def read_back(path, expected):
    """Read the file back and verify it holds exactly the entry."""
    with open(path, "r", encoding="utf-8") as handle:
        content = handle.read()
    if content != expected + "\n":
        raise ValueError("read-back mismatch: %r" % (content,))
    lines = content.splitlines()
    if len(lines) != 1:
        raise ValueError("expected one line, got %d" % len(lines))
    if len(lines[0]) > MAX_CHARS:
        raise ValueError("written line exceeds %d chars" % MAX_CHARS)
    return content


def main():
    line = validate(LINE)
    directory = output_dir()
    path = write_entry(line, directory)
    read_back(path, line)
    print(line)
    print("chars: %d/%d" % (len(line), MAX_CHARS))
    print("wrote: %s" % path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
