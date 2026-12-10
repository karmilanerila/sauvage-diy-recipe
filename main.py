"""Sauvage at Home: One DIY Recipe.

Writes a single short DIY perfume recipe to /output/entry.txt.
The recipe rebuilds the Dior Sauvage scent from its public notes:
Calabrian bergamot on top, Sichuan pepper, lavender and star anise
in the heart, ambroxan and vanilla at the base. Every material gets
a measurable proportion, the concentrate is built in layers so the
bright top note stays volatile, and the text closes with the four
safety notes a home blender needs.
"""

import os

RECIPE = (
    "DIY SAUVAGE \u2014 Eau de Parfum, 20%, 50 ml. "
    "Build the concentrate in layers so the top stays volatile. "
    "Days 1-7: 28 drops ambroxan 10% solution, 24 drops vanilla absolute, "
    "12 drops star anise \u2014 the warm base rests first. "
    "Days 8-10: add 48 drops lavender and 24 drops Sichuan pepper oil; "
    "the peppered heart blooms over the base. "
    "Day 11: add 64 drops Calabrian bergamot last, so the bright top "
    "never cooks off. Cap, shake daily, rest 14 days total in a cool "
    "dark cupboard. "
    "Dilute: pour in 40 ml perfumer's alcohol, rest 48 hours, chill "
    "24 hours, filter through coffee paper. Final: 20% concentrate, "
    "50 ml. "
    "Wear: bergamot flashes citrus, peppered lavender warms the middle, "
    "ambroxan and vanilla hold the drydown for hours. "
    "Safety: patch-test one drop on your inner arm, wait 24 hours; "
    "alcohol is flammable, no flame or spark nearby; mix by an open "
    "window; store upright, cool and dark."
)


REQUIRED_NOTES = (
    "bergamot",
    "Sichuan pepper",
    "lavender",
    "star anise",
    "ambroxan",
    "vanilla",
)


def main():
    text = RECIPE.strip()
    if not 1 <= len(text) <= 1000:
        raise ValueError("recipe must be 1-1000 characters, got %d" % len(text))
    missing = [n for n in REQUIRED_NOTES if n.lower() not in text.lower()]
    if missing:
        raise ValueError("recipe missing notes: %s" % ", ".join(missing))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
