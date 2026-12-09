"""make.fun entry: Small Refactor, 214 Files, One Line.

Writes one commit-message line to the output entry file.
The message is a fixed string: an AI agent's deadpan commit subject
after its small refactor quietly touched 214 files.
Gate: one line, 1-140 UTF-8 characters, no trailing newline.
Final line (Quick-reviewed, GLM pairwise 0.65 vs 0.35):
"refactor: small cleanup, 214 files, no behavior change (tests updated to agree)"
Verified: 79 characters, single line, deterministic output.
"""

import os

COMMIT_MESSAGE = "refactor: small cleanup, 214 files, no behavior change (tests updated to agree)"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # Write the message exactly once, with no trailing newline:
    # the gate counts every byte, so the file must be the line alone.
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(COMMIT_MESSAGE)
    print(entry_path)


if __name__ == "__main__":
    main()
