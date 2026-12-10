import os

"""One line from a houseplant that remembers every watering skipped."""

ENTRY = "Take your time — my leaves have only turned brown at the tips, curled at the edges, and started keeping a list."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)

if __name__ == "__main__":
    main()
