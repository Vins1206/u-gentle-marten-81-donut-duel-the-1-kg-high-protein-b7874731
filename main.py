#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt (1-1000 characters, UTF-8).

Stdlib only. No network, no randomness: the same text every run.
"""

import os

TEXT = (
    "THE 1-KG GYM DONUT - it lifts, you eat.\n"
    "Mix 1000g high-protein flour, 11g instant yeast, 120g sugar and 15g salt. "
    "Warm 480ml milk to 38C, whisk in 2 eggs. Pour in and knead 12 min until smooth "
    "and stretchy - strong flour earns its gluten. Rest 10 min, knead in 80g soft "
    "butter, 2 min more.\n"
    "Proof 60-90 min at 28C until doubled. Roll 1.5cm thick, cut 30 rings, "
    "proof 30-45 min until puffy and wobbly.\n"
    "Fry at 170-175C, 60-90 seconds a side, until deep gold outside and pillowy "
    "inside, smelling like a bakery at 6am. Drain 2 min on a rack - "
    "never paper, paper steams them soggy.\n"
    "GLAZE 1: Brown-butter vanilla - 150g icing sugar, 3 tbsp milk, 1 tsp vanilla, "
    "30g brown butter. GLAZE 2: Dark choc sea salt - 150g dark chocolate melted "
    "with 2 tbsp cream, flaky salt on top.\n"
    "TIPS: 1) Oil too cool = greasy sponge, too hot = raw middle - trust the "
    "thermometer. 2) Fry 3 at a time; crowding crashes the oil. "
    "3) Eat within 2 hours, or give day-olds a 10-second microwave hug."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"Wrote {len(TEXT)} characters to {path}")


if __name__ == "__main__":
    main()
