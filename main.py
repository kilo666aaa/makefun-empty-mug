"""Entry for the make.fun empty-mug bounty.

Writes the mug's one text (160 characters max) to /output/entry.txt.
"""
import os

TEXT = (
    "It's 3 PM. I'm empty, you're fading, and we both know coffee "
    "is the only meeting that matters. Refill me."
)
OUTPUT = "/output/entry.txt"


def main():
    assert len(TEXT) <= 160, "entry text exceeds the 160 character limit"
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
