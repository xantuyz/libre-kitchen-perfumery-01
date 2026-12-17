import os
from pathlib import Path

RECIPE = """Libre-Inspired Kitchen Perfume (30 g)
An original inspired-by blend, not the proprietary formula. Weigh on a 0.1 g scale into a glass spray bottle.
Base: musk fragrance oil 1.2 g, vanilla fragrance oil 0.8 g, cedarwood oil 0.6 g, ambergris-type fragrance oil 0.4 g.
Heart: lavender oil 0.8 g, orange blossom (neroli) oil 0.5 g, jasmine fragrance oil 0.5 g.
Top: mandarin oil 0.5 g, petitgrain oil 0.3 g, lavender oil 0.2 g, blackcurrant fragrance oil 0.2 g.
Perfumer's alcohol 24.0 g.
Add base, heart, then top, swirling after each. Pour in alcohol, cap, shake 30 seconds. Macerate 14 days in a dark, cool cupboard, shaking daily the first week; rest 2 days, then spray.
Patch test: spray your inner elbow, wait 24 hours, and skip it if you get itching or redness."""

GRAMS = [1.2, 0.8, 0.6, 0.4, 0.8, 0.5, 0.5, 0.5, 0.3, 0.2, 0.2, 24.0]
NOTES = [
    "lavender", "mandarin", "blackcurrant", "petitgrain", "orange blossom",
    "jasmine", "musk", "vanilla", "cedar", "ambergris",
]


def check_recipe(text):
    assert 1 <= len(text) <= 800, len(text)
    assert abs(sum(GRAMS) - 30.0) < 0.001
    lowered = text.lower()
    for note in NOTES:
        assert note in lowered, note
    assert "patch test" in lowered
    assert "macerate" in lowered


def main():
    check_recipe(RECIPE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
