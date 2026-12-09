#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single sentence -- one real-world upgrade that turns a packet
of instant noodles into a restaurant-grade bowl -- to /output/entry.txt.

The upgrade: a poached egg, its yolk left molten gold, melting into the
broth so plain noodles come out silky and restaurant-rich.

Deterministic: the same bytes on every run. Standard library only.
"""

import os

ENTRY = (
    "Drop one egg into the simmering broth and poach it until the yolk "
    "turns molten gold, turning plain noodles into a silky, "
    "restaurant-rich bowl."
)


def main() -> None:
    # Gate: one sentence, 1-180 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
