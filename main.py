"""BR540 at Home: one DIY recipe that recreates the Baccarat Rouge 540 scent profile.

Emits the recipe as plain text in entry.txt within the output directory
(default /output, or $OUTPUT_DIR). Uses the standard library only.
"""

import os

RECIPE = """BR540 at Home — Inspired-By EDP (25 ml, 20%)

Concentrate (5 ml): in an amber glass bottle, combine 0.05 ml saffron absolute, 0.7 ml jasmine absolute, 1.35 ml amberwood, 0.6 ml ambergris tincture, 0.5 ml fir balsam, 0.4 ml ambroxan (10%), 0.9 ml cedarwood, 0.3 ml oakmoss absolute (atranol-free) and 0.2 ml ethyl maltol (10%, sugar-cane sweetness). Add in that order — saffron-jasmine top, amber heart, resinous-woody base. Buy the materials from a perfumery supplier.

Macerate 4 weeks sealed in a cool, dark place, swirling weekly.

Dilute: add 20 ml perfumer's alcohol for 25 ml at 20%. Rest 1 more week; filter if cloudy.

Wear: 2 sprays on pulse points; warm and sweet, lasting 8+ hours.

Safety: patch-test one drop on your inner arm, wait 24 hours. Alcohol is flammable — mix away from flames. Store sealed and upright, away from heat and light; use within 12 months. Ready when the alcohol edge is gone and the scent smells rounded — if sharp, rest another week."""

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to {path}")


if __name__ == "__main__":
    main()
