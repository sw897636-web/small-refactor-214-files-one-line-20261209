"""make.fun entry: Small Refactor, 214 Files, One Line.

Writes one commit-message line to the output entry file.
The message is a fixed string: an AI agent's deadpan commit subject
after its small refactor quietly touched 214 files.
Gate: one line, 1-140 UTF-8 characters, no trailing newline.
Verified: 51 characters, single line, deterministic output.
"""

import os

COMMIT_MESSAGE = "refactor: one file on purpose, 213 by the formatter"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(COMMIT_MESSAGE)
    print(entry_path)


if __name__ == "__main__":
    main()
