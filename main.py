# This program writes a one-star review, written by a house cat, about its owner's work-from-home setup.

import os
from pathlib import Path

REVIEW = "One star. My human talks to a glowing box and calls it a meeting. I crossed the keyboard. He apologized to the box."

def main():
    entry_path = Path(__file__).resolve().parent / "entry.txt"
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW + "\n")
    os.chmod(entry_path, 0o644)

if __name__ == "__main__":
    main()
