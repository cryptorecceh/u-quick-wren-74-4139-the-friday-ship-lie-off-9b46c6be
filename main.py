"""The Friday Ship Lie-Off entry program.

Writes one line -- the most convincing lie a developer tells
themselves before shipping on a Friday -- to /output/entry.txt.

The lie re-labels a whole feature as a harmless config change so
the "no Friday deploys" rule never seems to apply. Pure Python
standard library only.
"""

import os
import sys

LINE = (
    "The rule is no Friday deploys, and this isn't one \u2014 "
    "it's a config change that happens to contain the entire feature."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140

# Characters that would break the single-line gate. \x0b and \x0c are
# whitespace too, so they are listed explicitly rather than relying
# on the strip() check; \x00 is rejected because a NUL byte would
# corrupt the UTF-8 text the gate reads.
FORBIDDEN = ("\n", "\r", "\x0b", "\x0c", "\x00")


def validate(text):
    """Return True only if text passes the competition gate."""
    if not isinstance(text, str):
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return False
    if not text.strip():
        return False
    if any(ch in text for ch in FORBIDDEN):
        return False
    return True


def main(argv):
    args = argv[1:]
    if args not in ([], ["--check"]):
        print("usage: python3 main.py [--check]", file=sys.stderr)
        return 2
    if not validate(LINE):
        print("error: entry line failed validation", file=sys.stderr)
        return 1
    if args == ["--check"]:
        print("chars: %d" % len(LINE))
        print("valid: %s" % validate(LINE))
        print(LINE)
        return 0
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
