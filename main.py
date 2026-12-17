"""The Perfect Iced Matcha Latte in Grams.

A make.fun entry by @liu-ruofan. Writes one short recipe, every
ingredient weighed in grams, to /output/entry.txt for the judge.
"""

import os
import sys
from pathlib import Path

# Balanced for a tall glass: strong enough to taste through the milk,
# sweet enough to round off the green edge, never bitter.
RECIPE = (
    "Sift 4 g ceremonial matcha into a bowl, add 55 g water at 78°C, "
    "and whisk in a fast W motion for 20 seconds until glossy and frothy; "
    "stir in 10 g honey while warm. Fill a glass with 120 g ice, pour in "
    "170 g cold milk, then slowly pour the matcha over the back of a spoon "
    "so it floats in a green layer. Stir once before drinking. "
    "Tip: whisk at 75–80°C, never boiling—hotter water turns ceremonial "
    "matcha bitter and dull."
)

DESTINATION = Path("/output/entry.txt")
LIMIT = 500


def recipe() -> str:
    text = RECIPE.strip()
    if not text:
        raise ValueError("the recipe is empty")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} characters is over the {LIMIT} limit")
    for needed in ("ceremonial matcha", "water", "milk", "honey", "whisk", "ice"):
        if needed not in text:
            raise ValueError(f"recipe is missing {needed!r}")
    return text


def main() -> None:
    if "--check" in sys.argv[1:]:
        text = recipe()
        print(f"{len(text)} characters: {text}")
        return
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(recipe(), encoding="utf-8")
    os.chmod(DESTINATION, 0o644)


if __name__ == "__main__":
    main()
