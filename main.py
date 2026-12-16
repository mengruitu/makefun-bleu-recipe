import os
from pathlib import Path


RECIPE = """Grapefruit & Cedar | Inspired by Bleu de Chanel
50 g perfume, 10% aromatics by weight. Use undiluted essential oils and pure jasmine absolute. FCF means furocoumarin-free.

Weigh in grams into a clean 100 mL amber bottle. Zero a 0.01 g scale before each addition.
Base: Virginia cedarwood 0.85, sandalwood 0.80, frankincense 0.50, patchouli 0.10.
Heart: ginger 0.20, nutmeg 0.05, jasmine absolute 0.05.
Top: grapefruit FCF 1.40, lemon FCF 0.85, pink pepper 0.15, peppermint 0.05.

Swirl the 5 g blend. Add 45 g perfumer's alcohol (95% ethanol). Cap, shake and macerate for 2 weeks.

Alcohol is flammable. Work with good ventilation, away from sparks and flames. Store sealed, cool, dark and out of children's reach. Check IFRA Category 4 limits and patch test the diluted perfume before wear."""


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
