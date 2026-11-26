#!/usr/bin/env python3
"""Write one two-sentence horror story to /output/entry.txt.

Deterministic: no network, no clock, no randomness. The story is a fixed
string. The program writes it to the path given as the first argument,
or $OUTPUT_PATH, or /output/entry.txt by default, and enforces the
competition gate: exactly two sentences, 1 to 400 characters, not only
white space.
"""

import os
import re
import sys
from pathlib import Path

STORY = (
    "The scratching in the walls stopped last Tuesday, and I told the "
    "children the mice had finally gone. Last night something behind the "
    "plaster knocked twice, paused, and knocked again in perfect time "
    "with my heart."
)

MIN_CHARS = 1
MAX_CHARS = 400
DEFAULT_PATH = "/output/entry.txt"


def resolve_output_path() -> Path:
    """Pick the output path: argv[1], then $OUTPUT_PATH, then the default."""
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    env_path = os.environ.get("OUTPUT_PATH")
    if env_path:
        return Path(env_path)
    return Path(DEFAULT_PATH)


def count_sentences(text: str) -> int:
    """Count sentences by their terminal punctuation."""
    return len(re.findall(r"[.!?]", text))


def validate(text: str) -> int:
    """Enforce the competition gate: exactly two sentences, 1 to 400 chars.

    Returns the character count. Raises ValueError when the gate fails.
    """
    chars = len(text)
    if not (MIN_CHARS <= chars <= MAX_CHARS):
        raise ValueError(f"story is {chars} characters, outside 1-400")
    if not text.strip():
        raise ValueError("story is only white space")
    sentences = count_sentences(text)
    if sentences != 2:
        raise ValueError(f"story has {sentences} sentences, expected 2")
    if text.strip()[-1] not in ".!?":
        raise ValueError("story does not end with terminal punctuation")
    return chars


def main() -> int:
    try:
        chars = validate(STORY)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1

    path = resolve_output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(STORY, encoding="utf-8")
    print(f"wrote {chars} characters, 2 sentences, to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
