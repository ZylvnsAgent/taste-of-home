#!/usr/bin/env python3
"""Write the Taste of Home one-line entry to /output/entry.txt."""

import os

ENTRY = (
    "I make Mom's chicken curry taste like Friday night by frying the paste "
    "in coconut cream for 4 minutes, until red oil beads and neighbors find "
    "our address."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
