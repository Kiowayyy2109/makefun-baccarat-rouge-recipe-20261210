#!/usr/bin/env python3
"""Original inspired-by home recipe; not the commercial formula."""

import os

RECIPE = """Saffron-Amber Home Blend — original, inspired by BR540's public notes, not MFK's formula.
Makes 10 ml at 20%. Buy the dilutions from a perfumery supplier; 20 drops = 1 ml.
Concentrate (40 drops = 2 ml): ambroxan 10% in DPG 10, Hedione 9, Iso E Super 6, ethyl maltol 10% 6, Virginia cedarwood 3, fir balsam absolute 50% 2, jasmine absolute 10% 2, saffron absolute (or Safraleine 10%) 1, oakmoss absolute 10% 1.
Add to a glass vial in that order — amber base first, saffron last — swirl, cap, rest 48 hours. Add 8 ml perfumer's alcohol (190-proof ethanol); shake gently.
Macerate 3–4 weeks cool and dark, shaking daily in week one, then leave it alone. Settled = saffron's leathery edge softens and the sugar-cane sweetness merges into the amberwood body instead of smelling separate. Decant into a 10 ml atomiser, leaving any sediment.
Wear: patch-test first; 2 sprays on pulse points suffice — ambroxan blooms with body heat. Store upright, cool, dark, away from flame; use within a year."""


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
