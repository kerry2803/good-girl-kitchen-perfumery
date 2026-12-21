#!/usr/bin/env python3
"""Write one Good Girl-inspired kitchen perfumery recipe to /output/entry.txt."""
import os

ENTRY = """Good Girl-inspired perfume, 50 g, 20% concentrate.
Weigh on 0.01 g scale (g, % of batch):
Heart, bright floral: tuberose absolute 1.50 g (3.0%, potent); jasmine sambac absolute 1.50 g (3.0%, potent).
Middle: coffee extract oil 1.20 g (2.4%, bitter, cuts sweet); cacao absolute 0.80 g (1.6%, dark depth).
Base, sweet: almond fragrance oil 1.00 g (2.0%, nutty, not carrier oil); tonka bean absolute 1.50 g (3.0%, warm); vanilla absolute 2.50 g (5.0%, largest, softens all).
Carrier: perfumer's alcohol 40.00 g (80.0%). Concentrate 10.00 g + alcohol = 50 g, 100%.
Mix in clean glass: vanilla, tonka, cacao, almond, coffee, florals last; add alcohol, seal, shake 30 seconds. No heat/water.
Cure 21 days cool/dark; shake daily week 1, rest 48 h, filter once if cloudy, bottle. Label date+ingredients.
Safety: cosmetic-grade oils, never above supplier maximum (if lower, cut that oil, top up alcohol). Patch test inside elbow, wait 24 h, stop if itchy/red. Away from flame/eyes; not on broken skin."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "entry.txt read-back mismatch"
    assert 1 <= len(written) <= 1000, "entry.txt outside 1-1000 character gate"
    print(ENTRY)


if __name__ == "__main__":
    main()
