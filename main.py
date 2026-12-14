#!/usr/bin/env python3
"""Write the battery's 3% verdict to /output/entry.txt for make.fun."""

import os

ENTRY = "At 3%, I've watched you open the fridge four times since midnight, as if new food loads on refresh like Instagram."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
