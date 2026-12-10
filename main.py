"""A kitchen-table tribute to Baccarat Rouge 540.

The original perfume is built on a very small set of published notes:
saffron and jasmine up top, amberwood and fir resin (standing in for the
ambergris facet) through the middle, and cedar holding the base down.
That simplicity is exactly why a home version is plausible at all — there
is no hundred-ingredient pyramid to reverse-engineer, just a handful of
materials that need to be balanced against each other.

My approach here leans on fragrance oils and absolutes that a hobbyist can
actually buy, rather than the captive aroma molecules a real perfumer
would reach for. Amberwood does the heavy lifting because the famous
warm, slightly sweet, almost cotton-candy glow of the original lives in
that woody-amber accord. Saffron is kept deliberately tiny: in the real
thing it reads as a metallic sparkle, and at home a heavy hand turns it
into leather and iodine within minutes.

The script itself is intentionally boring. It holds the recipe as one
constant, writes it to entry.txt inside whatever output directory the
harness points at, and echoes the text plus its length so I can sanity
check the character budget at a glance. All the interesting decisions
are in the proportions, not the plumbing.
"""

import os

# The recipe itself. I drafted it to stay comfortably inside the
# 1000-character gate while still naming real amounts, because a recipe
# that only says "add some amber oil" helps nobody recreate anything.
RECIPE = """Baccarat Rouge 540 at home (makes one 30 ml bottle)

Gather: saffron fragrance oil, jasmine absolute (or jasmine fragrance oil), amberwood/amber fragrance oil, fir balsam absolute, cedarwood oil, perfumer's alcohol (or 190-proof grain alcohol), a mixing vial, and a dark spray bottle.

Build the concentrate first: 2.5 ml amberwood oil, 1.2 ml jasmine, 0.6 ml fir balsam, 0.5 ml cedarwood, and only 0.2 ml saffron oil. Saffron is seasoning, not the main course — too much turns it leathery. Swirl gently, cap it, and let the oils marry for 48 hours somewhere cool and dark.

Add 25 ml perfumer's alcohol (about 17% strength), shake once, then macerate two to four weeks, shaking every few days. The harsh edge rounds off and the amber settles into that warm, spun-sugar glow.

To wear: two sprays maximum, neck and chest. It projects hard and lasts 8+ hours on skin, longer on fabric. An approximation, not the real formula, but the saffron-jasmine-amber skeleton reads unmistakably as BR540."""


def main() -> None:
    # The harness tells us where output belongs through an environment
    # variable; fall back to /output when running outside it.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)

    # Echo everything back so a quick local run doubles as a proofread.
    print(RECIPE)
    print()
    print(f"Character count: {len(RECIPE)}")


if __name__ == "__main__":
    main()
