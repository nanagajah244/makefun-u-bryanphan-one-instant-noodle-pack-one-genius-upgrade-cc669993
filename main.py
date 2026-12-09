#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single mouth-watering sentence describing the single best
real-world upgrade for a packet of instant noodles to /output/entry.txt.

The upgrade: tempering a raw egg yolk into the hot broth, whisked in
slowly so it emulsifies instead of scrambling, so the thin instant
broth turns silky, golden and glossy and coats every noodle like a
restaurant bowl. One ingredient, one move, done at home.
"""

import os

ENTRY = (
    "Slowly whisk one raw egg yolk into the steaming broth until it "
    "turns silky, golden and glossy, coating every noodle in rich, "
    "restaurant-smooth creaminess."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
    assert ENTRY.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
