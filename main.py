"""Midnight Pantry Rescue recipe card entry.

Writes one structured recipe card to /output/entry.txt. The dish is
savoury oats with egg-drop ribbons: rolled oats simmered at an exact
1:7 ratio on a minute timeline, finished off the heat so the egg sets
in ribbons. Every ingredient is a shelf or freezer staple, it cooks
in one small pan in six minutes, and the rescue rules for too thick
or too thin are printed on the card for a tired cook.
"""

import os

CARD = """Midnight Savoury Oats, Egg-Drop Ribbons
Serves 1: 6 minutes, one small pan, no chopping.
Need: 50g rolled oats, 350ml water (1:7), 1/2 stock cube, 40g frozen
peas, 1 egg beaten, 2 tsp soy sauce, 1 tsp sesame oil, chilli flakes,
1 tsp vinegar or lemon juice, pinch of pepper.
1. Minute 0: oats, water, stock in pan. Boil, simmer 2 minutes,
stirring twice, till oats swell and turn glossy.
2. Minute 2: peas in, simmer 1 minute more. It should pour like thick
porridge, not mound. Too thick: 30ml hot water. Too thin: boil
30 seconds uncovered.
3. Minute 3: heat off. Egg in a thin stream, stir slowly one way
20 seconds, so it sets in ribbons, not lumps.
4. Soy, sesame, vinegar, pepper over. Rest 1 minute; oats thicken as
they stand. Chilli flakes on top, eat from the pan.
Pro tip: egg off the heat. Boiling shreds it and turns oats gluey;
residual heat keeps both silky.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CARD)


if __name__ == "__main__":
    main()
