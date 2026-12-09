"""One Line, One Whole Story.

A deterministic program that writes a single one-line tiny story to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line: a woman who has set two plates every Sunday for eleven years
for a husband who left finally sets only one, and the empty chair
becomes hers instead of his. Character, turn, ending -- all in one line.
"""

import os

STORY = (
    "Every Sunday Mara set two plates, one for herself and one for the "
    "husband who left eleven years ago; tonight she set only one \u2014 "
    "and the empty chair, for the first time, felt like hers, not his."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(STORY)


if __name__ == "__main__":
    main()
