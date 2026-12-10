#!/usr/bin/env python3
"""Baccarat Rouge 540 home recipe (1000-character gate).

Original inspired-by blend from the public notes only: saffron and
jasmine on top; amberwood and ambergris in the heart; fir balsam,
cedar, sugar cane (ethyl maltol), ambroxan and oakmoss in the base.
Percentages sum to 100 and the millilitres sum to the 3.0 mL
concentrate that is then diluted to a wearable 15% EDP.
"""

import os

ENTRY = (
    "BR540-inspired home blend (original, from public notes; buy aroma "
    "chemicals/accords from a perfumery supplier). Concentrate 3.0 mL: "
    "amberwood accord 0.72 mL (24%), ambroxan 0.66 (22%), ethyl maltol "
    "(burnt sugar cane) 0.42 (14%), Atlas cedar 0.30 (10%), ambergris "
    "accord 0.24 (8%), jasmine absolute 0.18 (6%), fir balsam 0.18 (6%), "
    "saffron accord 0.15 (5%), low-atranol oakmoss 0.15 (5%).\n"
    "Method: warm 5 mL perfumer's alcohol, dissolve ethyl maltol and "
    "ambroxan first, stir in amberwood, ambergris accord, cedar, fir "
    "balsam and oakmoss, add jasmine and saffron last so the top stays "
    "bright. Top up with alcohol to 20 mL total (one 20 mL bottle of "
    "15% EDP). Macerate "
    "3-4 weeks in a dark cupboard, shaking daily the first week; the "
    "saffron-sugar opening softens into the amber-wood drydown.\n"
    "Wear: 2 sprays on pulse points, don't rub. Store cool and dark. "
    "Patch-test 24h first (oakmoss/saffron can irritate); alcohol is "
    "flammable — keep from flames and children."
)
MAX_CHARS = 1000


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
