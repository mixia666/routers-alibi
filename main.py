"""The Router's Alibi: write the router's excuse line to /output/entry.txt."""

import os

TEXT = "I didn't drop you — I just needed a minute alone after carrying your 4K stream, your video call, and your smart fridge's feelings."

OUT = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(TEXT)
    # The grader collects outputs as another user, so leave it readable.
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
