#!/usr/bin/env python3
"""make.fun entry: empty mug begs for a 3 PM refill."""
import os

TEXT = (
    "3 PM: I'm bone dry and the stapler's looking attractive. "
    "Refill me before I do something we both regret."
)


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w") as f:
            f.write(TEXT)
    except OSError:
        out_dir = "./output"
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w") as f:
            f.write(TEXT)
    print(path)


if __name__ == "__main__":
    main()
