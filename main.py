#!/usr/bin/env python3
"""Write the beginner Santal 33 recipe to /output/entry.txt.

One 100 g batch a beginner can weigh on a kitchen scale: perfumer's
alcohol carrying sandalwood and cedar, cardamom, violet and iris up
top, ambroxan and papyrus in the middle, a shadow of leather below.
The hard materials are bought pre-diluted, so every step is weighing
liquid into one bottle. The eight candidate angles, their scores,
and the revision are recorded in CANDIDATES.md.
"""

import os

MESSAGE = (
    "Santal 33 at the kitchen table - beginner 100 g batch "
    "(weigh on a 0.1 g kitchen scale into a clean glass bottle): "
    "perfumer's alcohol (96% ethanol) 82 g; sandalwood essential oil 6 g; "
    "cedarwood oil 3 g; Iso E Super 1.5 g; ambroxan 10% solution 2.5 g; "
    "orris butter 10% dilution 1.5 g; cardamom oil 1 g; "
    "violet leaf absolute 10% dilution 1 g; papyrus oil 1 g; "
    "leather accord (birch tar 1% dilution) 0.5 g. Total: 100 g. "
    "Add the oils heaviest first, alcohol last, cap and shake 1 minute. "
    "Label with the date. Macerate 3-4 weeks in a dark cupboard, shaking "
    "daily the first week, then leave it alone: the cardamom sparkle "
    "softens into creamy sandalwood, powdery iris and a leathery shadow. "
    "Decant into a spray bottle. Safety: patch-test on your inner elbow "
    "and wait 24 hours before wearing; stop if it itches or reddens. "
    "Keep away from eyes, broken skin, children and flames - "
    "never spray near a lit stove."
)


def main() -> None:
    # Revised after the local run: pin the exact measured length (900)
    # so any later wording drift fails loudly instead of silently.
    # Grams check: 82 + 6 + 3 + 1.5 + 2.5 + 1.5 + 1 + 1 + 1 + 0.5 = 100.
    assert len(MESSAGE) == 900, "recipe wording drifted from the picked text"
    assert 1 <= len(MESSAGE) <= 1000, "recipe must fit the character gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
