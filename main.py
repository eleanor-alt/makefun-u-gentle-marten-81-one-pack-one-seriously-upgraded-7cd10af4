#!/usr/bin/env python3
"""Miso-Butter Midnight Ramen: One Pack, One Seriously Upgraded Bowl.

Running this program prints the complete upgraded instant-noodle recipe
and writes it to /output/entry.txt, the text the make.fun judge compares
pairwise. Standard library only; deterministic.
"""

import os

RECIPE = """MISO-BUTTER MIDNIGHT RAMEN - ONE PACK, UPGRADED

BROTH: 1 tbsp miso, 15 g butter, 1 tsp sesame oil, 1 tsp rice vinegar, 1/2 tsp chilli flakes.
PROTEIN: 60 g chicken thigh, thin-sliced, in 1 tsp soy + 1/2 tsp cornstarch, 5 min.
VEG: 40 g cabbage, shredded; 30 g mushrooms, sliced; 2 spring onions.
EGG: 1 egg, soft-boiled 6.5 min.
TOPPINGS: 1 tbsp garlic-chilli oil, 1 tsp sesame, 1 tsp crushed peanuts.

1. Boil 500 ml water; cook egg 6.5 min, cool, peel.
2. Same pot, medium heat: simmer chicken 3 min, remove.
3. Noodles + sachet; 2.5 min on high. Stir in miso, butter, sesame oil, vinegar, chilli.
4. Add cabbage + mushrooms; cook 1 min. Off heat, rest 30 sec.
5. Bowl it: noodles, broth, chicken, egg, onions, chilli oil, sesame, peanuts.

VARIATIONS: (1) Tofu: 60 g pan-fried tofu + lime. (2) Gochujang: 1 tbsp gochujang + 1 tsp honey, sweet-spicy.
TIPS: (1) Miso off the boil, or it turns gritty. (2) Rest 30 sec so noodles firm up, never soggy. (3) Vinegar last keeps broth bright, not flat."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Print the recipe and write it to /output/entry.txt."""
    text = RECIPE.strip()
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(text)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("entry.txt did not round-trip cleanly")
    print(text)
    print(f"\nWrote {len(text)} characters to {OUTPUT_PATH} (verified)")


if __name__ == "__main__":
    main()
