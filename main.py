#!/usr/bin/env python3
"""Miso-Butter Midnight Ramen -- one pack, seriously upgraded.

Writes the competition entry (a single upgraded instant-noodle recipe)
to /output/entry.txt. Deterministic, standard library only.
"""

import os
import sys

ENTRY = """\
MISO-BUTTER MIDNIGHT RAMEN - ONE PACK, UPGRADED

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

MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> int:
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"entry is {len(text)} characters, outside the 1-1000 gate",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("read-back verification failed: written file differs", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
