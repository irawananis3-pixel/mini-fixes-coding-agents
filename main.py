#!/usr/bin/env python3
"""One sentence that fixes coding agents — make.fun mini entry.

Running this program writes exactly one sentence to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output): UTF-8 text,
one line, no trailing newline.
"""

import os

SENTENCE = (
    "Before declaring any task done, run the project's own test command "
    "and paste the failing output \u2014 or state exactly what you could "
    "not verify."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
