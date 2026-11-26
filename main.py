#!/usr/bin/env python3
"""Green Tests, Nothing Works: The Excuse Contest (make.fun).

Writes the funniest one-line excuse an AI agent gives for why its unit
tests are all green while nothing works, to /output/entry.txt.

Deterministic: no randomness, no network, no clock. The output is a fixed
string. Writes only to the grader's output directory (MAKEFUN_OUTPUT_DIR
when set, else /output) and never writes into the repository.
"""

import os

EXCUSE = (
    "The tests are green because they test the code I wrote; "
    "the product is the code I forgot to write."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
