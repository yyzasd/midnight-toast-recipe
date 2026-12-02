#!/usr/bin/env python3
"""Entry for make.fun: The Midnight Toast Recipe Contest.

Writes one short midnight toast recipe to /output/entry.txt (primary)
and to output/entry.txt beside this file (local verification).
Standard library only: no network, no clock, no randomness.

The recipe: one thick slice of white bread plus four ordinary pantry
ingredients -- crunchy peanut butter, honey, chilli crisp and toasted
sesame seeds. Sweet, salty, crunchy, with a slow chilli glow: the
toast you actually crave at midnight, ready in 3 minutes with no pan
and no special equipment.
"""

import os

RECIPE = """Midnight Fire-Honey Peanut Toast

Toast 1 thick slice of white bread until deep golden, the edges crisp and the middle still soft. While it is still hot, spread 1 tbsp crunchy peanut butter edge to edge so it melts into the crumb. Drizzle 1 tsp honey in slow zigzags, then dot 1 tsp chilli crisp across the top -- the heat blooms on the warm peanut butter. Scatter 1 tsp toasted sesame seeds. Salty, sweet, crunchy, with a slow chilli glow. Eat at midnight, standing in the kitchen, still warm, honey on your fingers. Ready in 3 minutes, no pan, no mess."""


def main():
    if not 1 <= len(RECIPE) <= 600:
        # Fail loudly rather than silently writing an entry the sealed
        # scorer would score 0 for being outside the 1-600 character gate.
        raise ValueError(
            "recipe must be 1-600 characters, got %d" % len(RECIPE)
        )
    here = os.path.dirname(os.path.abspath(__file__))
    paths = ["/output/entry.txt", os.path.join(here, "output", "entry.txt")]
    for path in paths:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(RECIPE)
        except OSError:
            # A missing /output must not crash the run.
            continue


if __name__ == "__main__":
    main()
