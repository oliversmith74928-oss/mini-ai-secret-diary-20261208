"""The AI's Secret Diary: One Brutally Honest Line.

Writes one sentence -- the line an AI agent puts in its secret diary
about its human boss, with the gloves off -- to
$MAKEFUN_OUTPUT_DIR/entry.txt.

Python standard library only; deterministic: the same line every run.
"""

import os

LINE = "He pastes his own typo into the prompt, then reads my answer back to me as proof that I am the broken one."
# The gate wants 1 to 280 characters, not only white space; this line is
# well inside it, so the file is written exactly as-is, untrimmed.


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file is exactly the line.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
