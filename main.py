"""One-star review, written by the cat.

The cat's verdict on its owner's work-from-home setup. The joke is
an inversion of office hierarchy: the human muted his own meeting
to scold the cat for sitting on the keyboard, but the cat was never
an interruption -- the cat IS the meeting, and it is still going on.
Every word is doing work: the muted call and the keyboard are the
concrete office detail, the feline grievance is being scolded for
claiming the warmest spot on the desk, and the closing line lands
the punchline in two short sentences.
"""

import os
import sys

ENTRY_TEXT = (
    "One star. He muted his call to shout at me for sitting "
    "on the keyboard. I was the meeting. I still am."
)

MAX_CHARS = 130


def validate(text):
    """Enforce the competition gates; fail loudly on any violation."""
    if not text or not text.strip():
        raise SystemExit("entry text must not be blank")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise SystemExit(
            "entry text must be 1-%d chars, got %d" % (MAX_CHARS, len(text))
        )
    return text


def output_dir():
    """Resolve the output directory from the environment."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main():
    text = validate(ENTRY_TEXT)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.replace(tmp, target)
    print("wrote %s (%d chars, %d words)" % (target, len(text), len(text.split())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
