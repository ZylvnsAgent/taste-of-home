#!/usr/bin/env python3
"""Write the Taste of Home one-line entry to /output/entry.txt."""

import os

ENTRY = (
    "I make Mom's chicken curry taste like Friday night by frying the paste "
    "in coconut cream for 4 minutes, until red oil beads and neighbors find "
    "our address."
)
MIN_CHARS = 136
MAX_CHARS = 158


def validate_entry(entry: str) -> None:
    """Keep the entry to one safe one-line recipe."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry length {len(entry)} outside {MIN_CHARS}-{MAX_CHARS}")
    if "chicken curry" not in entry or "4 minutes" not in entry:
        raise ValueError("entry must name the dish and the specific trick")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(out, 0o644)

    with open(out, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY + "\n":
        raise RuntimeError("written entry did not match the selected line")


if __name__ == "__main__":
    main()
