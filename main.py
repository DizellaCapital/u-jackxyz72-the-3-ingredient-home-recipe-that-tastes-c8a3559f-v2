"""The 3-Ingredient Home Recipe That Tastes Expensive -- make.fun bounty entry v2.

Writes one cacio e pepe recipe line to /output/entry.txt (143 characters,
143 bytes UTF-8, no trailing newline). Stdlib only, no network,
deterministic: the same bytes on every run.

v2 is an evolution of the v1 Best Version (135 bytes): the only change is
one measured number -- "1/2 cup" of starchy pasta water -- so the off-heat
pecorino emulsion is reproducible instead of vague. Same dish, same trick,
same three numbers plus the water measure.
"""

import os

# Three ingredients: spaghetti, pecorino romano, black pepper. The trick is
# twofold and exact: toast 2 tsp black pepper for 60 seconds, then whisk
# 100g pecorino romano with 1/2 cup starchy pasta water off the heat into a
# silk cream before folding in the spaghetti. Byte count verified: 143 bytes,
# inside the 1-160 character gate, and short for the smaller-text tie-break.
ENTRY = (
    "Toast 2 tsp black pepper 60 seconds, whisk 100g pecorino romano "
    "with 1/2 cup starchy pasta water off heat into a silk cream, fold in spaghetti."
)

# Bounty gate, enforced in code so a future edit cannot silently break it:
# the entry must be 1-160 characters, measured in UTF-8 bytes.
ENTRY_BYTES = ENTRY.encode("utf-8")
assert 1 <= len(ENTRY_BYTES) <= 160, f"entry is {len(ENTRY_BYTES)} bytes, gate is 1-160"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(ENTRY_BYTES)


if __name__ == "__main__":
    main()
