"""Good Girl, Inspired: A Kitchen Perfumery Recipe.

Writes one beginner DIY perfume recipe (max 1000 characters) built only
from the public Good Girl notes to /output/entry.txt.
"""

RECIPE = """Good Girl, Inspired - Kitchen Perfumery (50 g, 20% parfum)
Notes only: the 7 public Good Girl notes, as oils/absolutes. Perfumer's alcohol is the scentless carrier.
Weigh on a 0.1 g kitchen scale into a glass beaker:
Tuberose 2.4 g
Jasmine sambac 1.8 g
Almond 1.4 g
Coffee 1.2 g
Vanilla 1.2 g
Tonka bean 1.1 g
Cacao 0.9 g
Total 10.0 g: tuberose-jasmine heart bright and floral, coffee-cacao warm in the middle, almond-tonka-vanilla sweet at the base.
1) Base first: almond, vanilla, tonka. Stir 30 sec.
2) Add tuberose and jasmine sambac. Stir.
3) Add coffee and cacao last. Stir until even.
4) Add 40.0 g perfumer's alcohol. Stir gently 1 minute.
5) Pour into a dark 50 ml spray bottle, cap, label the date.
Maceration: rest in a cool, dark cupboard 21 days. Shake daily for 7 days, then leave still. Smell day 14; ready day 21.
Safety: patch-test first: 1 spray on inner elbow, wait 24 hours; stop if red, itchy or burning. Never use undiluted oils on skin; keep from eyes, flames, children.
"""


def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, len(text)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
