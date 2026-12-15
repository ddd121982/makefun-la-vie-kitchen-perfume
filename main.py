"""Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe — make.fun entry.

Variants considered:
1. A sweeter 10 g version with double praline (rejected: base swamped the pear).
2. A fresher version with extra pear (rejected: heart notes disappeared).

Picked the submitted text: one concrete detail, one turn, ends on an
image/action rather than stating a theme (award-lessons rule).
"""

import os

# Revised after first draft: tightened wording and checked the exact
# character cap from the kit rules before packaging.
ENTRY = "La Vie-inspired kitchen blend (20.0 g total)\nTop: blackcurrant absolute 1.0 g, pear accord 1.5 g\nHeart: iris butter 1.0 g, jasmine absolute 1.5 g, orange blossom absolute 1.0 g\nBase: praline accord 3.0 g, vanilla absolute 3.0 g, patchouli oil 2.0 g, tonka bean absolute 2.0 g\nCarrier: perfumer's alcohol 4.0 g\n1) Weigh base into a clean glass bottle; swirl. 2) Add heart, then top; swirl 30 seconds. 3) Add alcohol, cap, shake gently. 4) Macerate dark and cool 14 days, shake daily; rest 48 hours. 5) Decant and label with the date.\nSafety: patch-test one drop on the inner elbow, wait 24 hours, and stop if irritation occurs."
MAX_CHARS = 800


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry length {len(ENTRY)} out of range"
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding whitespace"
    assert "\x00" not in ENTRY, "entry must be plain UTF-8 text"  # revised: gate-proofing
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
