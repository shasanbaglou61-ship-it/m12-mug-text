"""Writes a one-line office joke to /output/entry.txt for the make.fun contest."""
import os

OUT_DIR = "/output"
TEXT = "It's 3 PM. You watered the fern at 2:45 and walked past me twice. I saw everything, Greg. Bring the kettle."
assert 1 <= len(TEXT) <= 160, "TEXT must be 1-160 characters"


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
