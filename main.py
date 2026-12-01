#!/usr/bin/env python3
"""One-Line Tech Roast — writes a single roast line to /output/entry.txt.

Pure stdlib. The line is a fixed, pre-validated string: an AI-job-replacement
roast whose twist lands on the final words ("five times") — the replacer
needing the replaced to rewrite its prompt.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# Tie-break is bytes (smaller wins); target budget is 100 bytes.
MAX_BYTES = 100

LINE = "The AI promised to replace my job, then asked me to rewrite its prompt five times."


def validate_entry(line):
    """Gate: exactly one line, 1-160 chars, non-blank, UTF-8, <=100 bytes."""
    if not isinstance(line, str):
        return False
    if line != line.strip() or not line.strip():
        return False
    if "\n" in line or "\r" in line:
        return False
    if not 1 <= len(line) <= 160:
        return False
    try:
        encoded = line.encode("utf-8")
    except UnicodeEncodeError:
        return False
    if len(encoded) > MAX_BYTES:
        return False
    return True


def main():
    if not validate_entry(LINE):
        raise SystemExit("invalid entry line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print("wrote %d bytes to %s" % (len(LINE.encode("utf-8")), OUTPUT_PATH))


if __name__ == "__main__":
    main()
