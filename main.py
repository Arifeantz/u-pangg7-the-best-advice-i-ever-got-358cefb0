#!/usr/bin/env python3
"""The Best Advice I Ever Got — make.fun entry.

Writes one sentence, the best advice the writer ever received,
to /output/entry.txt. Deterministic, no network, no randomness.
"""

import os

# One sentence, three beats: a named person in a concrete scene
# (Grandpa Joe, seventy-three, fixing radios at the kitchen table),
# the advice itself (never borrow money to look rich), and a closer
# that recontextualises it twenty years on (never had to pay for it).
ENTRY = (
    "My grandpa Joe, seventy-three and still fixing radios at the "
    "kitchen table, told me never to borrow money to look rich — and "
    "twenty years on, it is still the only advice I have never had "
    "to pay for."
)


def main() -> None:
    # The sealed gate requires 1-200 UTF-8 characters, non-blank,
    # exactly one sentence: fail loudly rather than write a bad entry.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars"
    assert text.count(".") == 1 and text.endswith("."), "not one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
