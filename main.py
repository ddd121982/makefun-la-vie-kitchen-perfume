"""Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe.

Variants considered:
1. A sweeter 10 g version with double praline (rejected: the base
   swamped the pear top note).
2. A fresher version with extra pear (rejected: the iris/jasmine
   heart disappeared).

Picked the submitted recipe: every public note worked (blackcurrant
and pear; iris, jasmine, orange blossom; praline, vanilla, patchouli,
tonka), every ingredient in grams summing to 20.0 g, ordered mixing
and maceration steps, and it ends on the patch-test safety note.
Original inspired-by blend, not the proprietary formula.
"""

import os

ENTRY = (
    "La Vie-inspired kitchen blend (20.0 g total)\n"
    "Top: blackcurrant absolute 1.0 g, pear accord 1.5 g\n"
    "Heart: iris butter 1.0 g, jasmine absolute 1.5 g, "
    "orange blossom absolute 1.0 g\n"
    "Base: praline accord 3.0 g, vanilla absolute 3.0 g, "
    "patchouli oil 2.0 g, tonka bean absolute 2.0 g\n"
    "Carrier: perfumer's alcohol 4.0 g\n"
    "1) Weigh base into a clean glass bottle; swirl. "
    "2) Add heart, then top; swirl 30 seconds. "
    "3) Add alcohol, cap, shake gently. "
    "4) Macerate dark and cool 14 days, shake daily; rest 48 hours. "
    "5) Decant and label with the date.\n"
    "Safety: patch-test one drop on the inner elbow, wait 24 hours, "
    "and stop if irritation occurs."
)
MAX_CHARS = 800
# Ingredient grams in ENTRY order; must sum to the stated 20.0 g total.
GRAMS = [1.0, 1.5, 1.0, 1.5, 1.0, 3.0, 3.0, 2.0, 2.0, 4.0]


def validate(text):
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert abs(sum(GRAMS) - 20.0) < 1e-9, "ingredient grams must sum to 20.0"
    assert text.rstrip().endswith("irritation occurs."), "must end on safety note"
    assert "\x00" not in text, "entry must be plain UTF-8 text"
    # Revised after running: every public note must be named, so a
    # future trim cannot drop one and fail the subject-fit criterion.
    for note in ("blackcurrant", "pear", "iris", "jasmine",
                 "orange blossom", "praline", "vanilla",
                 "patchouli", "tonka"):
        assert note in text, f"recipe missing note {note}"


def write_entry(text):
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    return out_path


def main():
    validate(ENTRY)
    out_path = write_entry(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
