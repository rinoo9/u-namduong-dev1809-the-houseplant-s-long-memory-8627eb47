"""The Houseplant's Long Memory - make.fun entry.

Writes the houseplant's one-line note to entry.txt.
One line, polite on the surface and cutting underneath, with one
concrete detail of plant life and no explanation of the joke.
"""

import os

LINE = "Take your time \u2014 my leaves have only turned brown at the tips, curled at the edges, and started keeping a list."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
