"""Write one short, kitchen-scale perfume recipe to /output/entry.txt.

The formula is data; the batch size and the dilution printed in the text are
computed from it, so the grams a beginner weighs always add up to the total
they are promised. Standard library only, no network, no clock, no randomness.
"""

import sys
from pathlib import Path

MAX_CHARS = 1000
MAX_WORDS = 120
GRAMS_PER_ML = 0.82  # mostly ethanol, with a little oil and vanillin
DILUTION_PARTS = 10  # 1 part aromatic in 10 parts of dilution

# Both lists are in pouring order, so the recipe can say "top to bottom".
BASE = [("Vanillin crystals", 1), ("Perfumer's alcohol", 22)]
DILUTED = [
    ("Coffee absolute", 8),
    ("Patchouli oil", 4),
    ("Cedarwood oil", 4),
    ("Jasmine absolute", 3),
    ("Orange blossom absolute", 3),
    ("Pink pepper oil", 3),
    ("Pear (hexyl acetate)", 2),
]


def total_grams():
    return sum(grams for _, grams in BASE + DILUTED)


def strength_percent():
    pure = BASE[0][1] + sum(grams for _, grams in DILUTED) / DILUTION_PARTS
    return 100 * pure / total_grams()


def render():
    total = total_grams()
    ml = round(total / GRAMS_PER_ML / 5) * 5
    listed = [[f"{name} {grams}g" for name, grams in part] for part in (BASE, DILUTED)]
    lines = [
        f"Black Coffee Bloom: {total}g (about {ml}ml), "
        "inspired by Black Opium's public notes; unaffiliated.",
        "",
        "Buy from perfumery suppliers:",
        *listed[0],
        "",
        f"Each diluted first, 1g plus {DILUTION_PARTS - 1}g alcohol "
        f"({100 // DILUTION_PARTS}%):",
        *listed[1],
        "",
        "1. Away from flames, stir vanillin into alcohol in glass until clear.",
        "2. Weigh in the rest, top to bottom; cap, swirl 1 minute.",
        "3. Macerate 14 days, cool and dark, swirling daily.",
        "4. Coffee-filter into dark glass; cure 14 more days.",
        "5. Patch-test 1 drop, inner elbow, 24 hours; "
        "don't wear if irritated.",
        "",
        "Spray a dark scarf; store capped, cool, dark, 12 months.",
    ]
    return "\n".join(lines) + "\n"


def check(text):
    """Return the reasons this text must not be shipped."""
    problems = []
    if len(text) > MAX_CHARS:
        problems.append(f"{len(text)} characters, limit {MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        problems.append(f"{len(text.split())} words, limit {MAX_WORDS}")
    for name, grams in BASE + DILUTED:
        if not isinstance(grams, int) or grams < 1:
            problems.append(f"{name} cannot be weighed on a 1 g kitchen scale")
        if f"{name} {grams}g" not in text:
            problems.append(f"{name} is missing from the text")
    if not 5 <= strength_percent() <= 20:
        problems.append(f"strength {strength_percent():.1f}% is out of range")
    return problems


def main():
    target = Path(sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt")
    text = render()
    problems = check(text)
    if problems:
        sys.exit("refusing to write: " + "; ".join(problems))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
