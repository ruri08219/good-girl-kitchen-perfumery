"""Good Girl, Inspired: A Kitchen Perfumery Recipe.

Writes one beginner DIY perfume recipe (max 1000 characters) built only
from the public Good Girl notes to /output/entry.txt.
"""

RECIPE = """Good Girl Inspired - Kitchen Perfumery (50 g, 20% parfum)
Only the 7 public notes below, as oils/absolutes (not raw beans). Perfumer's alcohol is the scentless carrier.
Weigh on a 0.1 g scale, clean glass beaker:
Tuberose 2.4 g
Jasmine sambac 1.8 g
Almond 1.4 g
Coffee 1.2 g
Vanilla 1.2 g
Tonka bean 1.1 g
Cacao 0.9 g
Total 10.0 g: tuberose-jasmine bright floral heart, coffee-cacao warm middle, almond-tonka-vanilla sweet base.
1) Base first: almond, vanilla, tonka. Stir 30 sec, clean spoon.
2) Add tuberose + jasmine sambac. Stir 30 sec.
3) Add coffee + cacao last, so they do not dominate. Stir until even.
4) Add 40.0 g perfumer's alcohol. Stir gently 1 minute.
5) Funnel into a dark 50 ml spray bottle. Cap; label name + date.
Macerate cool and dark 21 days. Shake daily days 1-7, then leave still. Smell day 14; use from day 21.
Safety: patch test: 1 spray, inner elbow, wait 24 h; stop if red, itchy or burning. Never use undiluted oils on skin. Keep from eyes, flames, children.
"""


def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, len(text)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
