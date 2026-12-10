"""The Houseplant's Long Memory.

A one-line entry for the make.fun bounty
"u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47".

The entry is a single line spoken by a long-neglected houseplant.
It is written to entry.txt in the output directory so the judge
can read it, and printed to stdout for the run log.
"""

import os

ENTRY = (
    "Take your time \u2014 my leaves have only turned brown at the tips, "
    "curled at the edges, and started keeping a list."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    with open(entry_path, "r", encoding="utf-8") as handle:
        written = handle.read().rstrip("\n")
    assert written == ENTRY, "entry.txt does not match the entry"
    print(ENTRY)


if __name__ == "__main__":
    main()
