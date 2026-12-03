# The entry: one glass being poured out, a wallet that has been literally liquidated.
import os

LIQUIDATED = "🫗"
OUTPUT_DIR = "/output"


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    target = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as out:
        out.write(LIQUIDATED)


if __name__ == "__main__":
    main()
