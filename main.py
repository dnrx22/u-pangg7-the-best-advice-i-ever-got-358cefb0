#!/usr/bin/env python3
"""Write one sentence to entry.txt: the best advice I ever received.

The sentence is written to MAKEFUN_OUTPUT_DIR when set, otherwise to
/output. Deterministic: the same bytes on every run. Stdlib only.
"""

import os
import sys

SENTENCE = (
    "My grandfather told me: never borrow money to look rich, because the "
    "interest will eat you alive before anyone even notices."
)


def validate(sentence: str) -> None:
    if not sentence or not sentence.strip():
        raise ValueError("sentence must not be empty or only whitespace")
    if len(sentence) > 200:
        raise ValueError(
            "sentence must be at most 200 Unicode code points, got "
            f"{len(sentence)}"
        )
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must not contain a newline")
    if sentence.count(".") != 1 or not sentence.rstrip().endswith("."):
        raise ValueError("sentence must be a single sentence ending in '.'")


def main() -> int:
    validate(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(SENTENCE + "\n")
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
