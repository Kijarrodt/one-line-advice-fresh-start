#!/usr/bin/env python3
"""One-line advice for a fresh start.

Writes a single sentence of advice for someone beginning again to
/output/entry.txt. The line is kept in one place (ADVICE) so the
program's whole behaviour is easy to audit: validate, then write.
"""

import os
import sys

ADVICE = (
    "Finish one small thing before noon, and let that single "
    "finished task prove you can begin again."
)

LINE = ADVICE

MIN_CHARS = 1
MAX_CHARS = 120
TARGET_PATH = "/output/entry.txt"


def problems(text):
    """Return a list of everything wrong with the candidate line."""
    found = []
    if not isinstance(text, str):
        return ["line is not text"]
    if text != text.strip():
        found.append("line has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        found.append("line spans more than one line")
    if any(ord(ch) < 32 for ch in text):
        found.append("line contains control characters")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        found.append("line is not valid UTF-8 text")
    if not text.strip():
        found.append("line is empty or only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        found.append(
            "line is %d characters, outside %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1 or not text.endswith("."):
        found.append("line is not exactly one sentence")
    return found


def deliver(text, path):
    """Write the line as UTF-8 with no trailing newline, mode 0644."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


def main(argv):
    issues = problems(LINE)
    if issues:
        for issue in issues:
            print("invalid: " + issue, file=sys.stderr)
        return 1
    if "--check" in argv[1:]:
        print("valid: %d characters, one sentence" % len(LINE))
        return 0
    deliver(LINE, TARGET_PATH)
    print("wrote %d characters to %s" % (len(LINE), TARGET_PATH))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
