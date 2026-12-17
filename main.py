"""Kitchen Candle: an original Mahogany Teakwood-inspired recipe card.

Built only from the public notes (rich mahogany, black teakwood, dark oak,
frosted lavender). Not the proprietary formula.
"""
import os

RECIPE = """Mahogany Teakwood-inspired candle: my blend from its public notes, not the brand formula.
One 250 ml jar, ~70 mm across. Weigh: 200 g soy container wax; 16 g fragrance (8% of wax): 6.5 g black teakwood, 5 g rich mahogany, 3 g dark oak, 1.5 g frosted lavender fragrance oils, candle-safe, under supplier caps; woods carry it, lavender just lifts the top; one ECO 8 cotton wick; thermometer.
1. Stick wick centred in the clean, dry jar; warm the jar for adhesion.
2. Melt wax in a jug in a pan of water to 75°C; never direct heat.
3. Off heat at 65°C, add fragrance, stir gently 2 full minutes so it binds, not sweats out.
4. At 58-60°C pour slowly down the wall, centre wick with chopsticks, leave undisturbed 24 hours.
5. Lid, cure 14 days (soy lit sooner smells thin). First burn 2-3 hours until the melt pool reaches the glass, or it tunnels.
Safety: trim wick to 5 mm each burn, burn on a heatproof surface, never leave lit unattended or over 4 hours, stop with 10 mm of wax left.
"""


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
