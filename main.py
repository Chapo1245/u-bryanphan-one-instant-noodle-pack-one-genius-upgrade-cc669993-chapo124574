#!/usr/bin/env python3
"""R2 entry: one instant-noodle upgrade, written to /output/entry.txt.

The entry is a single sentence (136 characters) describing one real-world
upgrade: a knob of butter melting into the broth.
"""

import os

ENTRY = (
    "Drop a knob of butter into the steaming broth and let it melt into a "
    "glossy, savory silk that coats every strand like a ramen-shop bowl."
)


def main():
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError("entry must be 1-180 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
