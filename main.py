"""The Funniest Sick-Day Excuse — make.fun entry.

Writes one sick-day excuse line to /output/entry.txt. The line is a
single sentence under 200 characters, scored by the house judge against
the brief in RULES.txt: half believable, fresh idea, twist near the end,
sounds like a real person typing, no wasted words.

Stdlib only. No network, no files read besides this one.
"""

import os
import sys

# The excuse. Beat one: a concrete scene (doctor's Post-it on the laptop).
# Beat two: the power reversal — IT, not the illness, is what quarantines me.
EXCUSE = (
    "My doctor wrote 'rest' on a Post-it and stuck it to my laptop, "
    "and IT flagged it as a security threat, "
    "so I'm quarantined by two departments."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text):
    """Mirror the sealed gate scorer: UTF-8, 1-200 chars, not only whitespace."""
    if not text or not text.strip():
        return False, "empty or whitespace-only"
    if len(text) > MAX_CHARS:
        return False, "over %d characters" % MAX_CHARS
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False, "not UTF-8"
    if "\n" in text or "\r" in text:
        return False, "must be a single line"
    return True, "ok"


def main():
    ok, reason = validate(EXCUSE)
    if not ok:
        print("gate check failed: %s" % reason, file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE)
    # Read it back and confirm the file on disk is byte-identical to the
    # validated line, so a silent write failure can never pass as success.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != EXCUSE:
        print("round-trip check failed: file differs from the excuse",
              file=sys.stderr)
        return 1
    print("wrote %d chars to %s" % (len(EXCUSE), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
