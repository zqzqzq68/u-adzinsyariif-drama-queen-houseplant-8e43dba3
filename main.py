"""Drama Queen Houseplant: one line from a neglected houseplant.

The program writes a single fixed line of text to entry.txt in the
output directory. The line never changes between runs, so two runs
produce identical bytes.
"""

import os

LINE = (
    "I have gone forty-one days without water, which I am now calling "
    "a hostage situation, because 'neglect' felt too generous to you."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
