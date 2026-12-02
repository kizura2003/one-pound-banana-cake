#!/usr/bin/env python3
"""Entry for make.fun's "One Pound, One Perfect Banana Cake".

The competition: one complete classic banana cake recipe built on one
pound each of flour, butter, sugar, eggs and very ripe bananas, every
amount repeated in grams, with mixing and baking steps (times and
temperatures), two variations and three fail-proof tips — all inside
1000 characters. A judge model compares recipes two at a time, weighing
completeness first, then clarity for a beginner, then how delicious the
cake sounds, then the variations and tips.

Our recipe keeps the pound-cake skeleton honest (equal weights, creamed
butter and sugar, eggs one at a time) and spends its characters on the
details a beginner actually fails without: black-spotted bananas,
room-temperature eggs, a gentle fold, and an overnight rest that makes
the banana flavour bloom.

This program writes the recipe (UTF-8, no trailing newline) to
``/output/entry.txt``, the file the sealed gate checks and the judge
reads. Standard library only; nothing is read from outside this repo.
"""

from __future__ import annotations

import os
import sys

# The recipe itself. Every required part is present: the five pound
# ingredients with gram equivalents, the extras, numbered mixing and
# baking steps with times and temperatures, two variations, three tips.
RECIPE = """ONE-POUND BANANA CAKE
1 lb (454 g) each: plain flour, soft butter, golden caster sugar, eggs (about 8), very ripe bananas, mashed.
Plus: 2 tsp baking powder, 1 tsp bicarbonate of soda, 1 tsp fine salt, 2 tsp vanilla, 120 ml milk.
Heat oven to 170C (150C fan / 340F). Line a 23 cm (9 in) round tin.
1. Beat butter and sugar 5 min until pale and fluffy.
2. Beat in eggs one at a time, with a spoon of flour each.
3. Fold in bananas, vanilla and milk.
4. Sift in flour, raising agents and salt; fold gently until just combined.
5. Bake 55-65 min until golden and a skewer comes out clean. Cool 15 min in the tin.
Variations: (1) Add 100 g chopped walnuts and 1 tsp cinnamon. (2) Swirl 150 g chocolate-hazelnut spread through the top before baking.
Tips: (1) Bananas must be black-spotted; pale fruit gives weak flavour. (2) Room-temperature eggs and no overmixing after the flour keep the crumb moist and the rise even. (3) Rest the cake overnight; the banana flavour deepens by morning."""

# Where the grader expects the finished entry, and the local fallback
# used when /output cannot be created (e.g. a dry run by hand).
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")
HERE = os.path.dirname(os.path.abspath(__file__))
FALLBACK_FILE = os.path.join(HERE, "output", "entry.txt")

# The gate: UTF-8 text of 1 to 1000 characters, not only white space.
MAX_CHARS = 1000


def deliver(text: str, destination: str) -> str:
    """Write the recipe to the destination, creating its folder."""
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as fh:
        fh.write(text)
    return destination


def main() -> int:
    if not RECIPE.strip() or len(RECIPE) > MAX_CHARS:
        print(f"error: the recipe breaks the gate ({len(RECIPE)} chars)", file=sys.stderr)
        return 1

    try:
        written = deliver(RECIPE, OUTPUT_FILE)
    except OSError as exc:
        print(f"warning: cannot write {OUTPUT_FILE} ({exc}); using fallback")
        written = deliver(RECIPE, FALLBACK_FILE)

    # Read it back: the file on disk, decoded as UTF-8, must be the
    # recipe and nothing else — no stray newline, no truncation.
    with open(written, encoding="utf-8") as fh:
        on_disk = fh.read()
    if on_disk != RECIPE:
        print("error: the written file does not match the recipe", file=sys.stderr)
        return 1

    print(f"recipe written to {written} ({len(on_disk)} chars, verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
