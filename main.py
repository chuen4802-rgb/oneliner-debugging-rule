#!/usr/bin/env python3
"""Write the one-sentence debugging rule to /output/entry.txt.

Deterministic, standard library only. The entry is a single sentence
(161 characters), written exactly as given, with no trailing newline.
"""

import os

# The em dashes (U+2014) are part of the entry text as written; do not
# replace them with hyphens or ASCII dashes.
LINE = (
    "A function that returns success while failing is worse than a crash: "
    "assert on the real outcome \u2014 the row written, the file moved "
    "\u2014 never on the exit code alone."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"entry must be 1..200 chars, got {len(LINE)}"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
