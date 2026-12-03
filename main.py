"""Midnight Cinnamon Roll Toast - entry for The Midnight Toast Recipe Contest.

Builds the contest entry (a 4-minute cinnamon-roll toast: ready in 4 minutes,
one knife, no washing up) and writes it to /output/entry.txt, enforcing the
contest's 1-600 character gate.
"""

import os
import sys

DISH_NAME = "Midnight Cinnamon Roll Toast"

ENTRY = """Midnight Cinnamon Roll Toast

Toast 1 thick slice of brioche until golden at the edges and soft in the middle. Mash 1 tbsp soft butter with 1 tbsp brown sugar, 1/2 tsp cinnamon and 2 drops vanilla extract into a spiced paste. Spread it thick on the hot toast, then pop it back under the grill for 60 seconds, until the sugar bubbles and the kitchen smells like a bakery at 2 a.m. The butter soaks in, the top goes crackly-sweet, the cinnamon warms your throat. A cinnamon roll with no waiting -- eat it warm, licking sticky cinnamon sugar off your fingers. 4 minutes, one knife, no washing up."""

MIN_CHARS = 1
MAX_CHARS = 600
OUTPUT_PATH = "/output/entry.txt"


def entry_length_ok(text: str) -> bool:
    """True when the entry sits inside the contest character window."""
    return MIN_CHARS <= len(text) <= MAX_CHARS


def persist_entry(text: str, destination: str) -> None:
    """Write the entry to disk, creating the output folder if needed."""
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(destination, 0o644)


def main() -> int:
    if not ENTRY.startswith(DISH_NAME):
        print(f"entry must open with the dish name {DISH_NAME!r}", file=sys.stderr)
        return 1
    if not entry_length_ok(ENTRY):
        print(
            f"entry length {len(ENTRY)} outside {MIN_CHARS}-{MAX_CHARS} chars",
            file=sys.stderr,
        )
        return 1
    persist_entry(ENTRY, OUTPUT_PATH)
    print(f"wrote {len(ENTRY)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
