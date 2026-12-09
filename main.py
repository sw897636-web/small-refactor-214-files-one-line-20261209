#!/usr/bin/env python3
"""Write the Small Refactor one-line commit message to entry.txt.

The entry is a single fixed line: the funniest commit message an AI
agent could post after its "small refactor" quietly touched 214 files.
Nothing here is computed or random; the output is fully deterministic.
"""

import os

ENTRY_LINE = "refactor: small cleanup, 214 files, no behavior change (tests updated to agree)"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        # No trailing newline: the gate counts exactly one line, 1-140 chars.
        handle.write(ENTRY_LINE)
    print(entry_path)


if __name__ == "__main__":
    main()
