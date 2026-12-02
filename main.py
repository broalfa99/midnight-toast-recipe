#!/usr/bin/env python3
"""Midnight Soy-Honey Butter Toast.

Writes one short toast recipe to /output/entry.txt for the make.fun
Midnight Toast Recipe Contest: one slice of bread, at most four ordinary
pantry ingredients, fast steps a first-time cook can follow.

Recipe: thick milk bread + salted butter, soy sauce, honey, toasted
sesame seeds (4 pantry ingredients). Pan-fried until the glaze turns
caramel-dark: salty, sweet, buttery, crackling crust, five minutes, one pan.
"""

import os

RECIPE = (
    "Midnight Soy-Honey Butter Toast\n"
    "\n"
    "Take one thick slice of milk bread. Melt 1 tablespoon of salted butter "
    "in a pan, stir in 1 teaspoon of soy sauce and 1 teaspoon of honey until "
    "it turns glossy and dark as caramel. Lay the bread in and fry it a "
    "minute a side, pressing gently, until the edges crisp and the glaze "
    "sinks golden into the crumb. Lift it out, spoon the last of the pan "
    "glaze over the top, and scatter 1 teaspoon of toasted sesame seeds. "
    "Salty, sweet, buttery, with a crackling crust — five minutes, one pan, "
    "no midnight regrets."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 600 characters.
    assert 1 <= len(RECIPE) <= 600, f"recipe is {len(RECIPE)} chars"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {path} ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
