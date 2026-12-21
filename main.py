#!/usr/bin/env python3
"""Write the two-stage Good Girl-inspired recipe to entry.txt."""
import os

ENTRY = """Good Girl-inspired perfume, 50.00 g, 20% concentrate, two-stage cure. Weigh in grams (0.01 g scale); % is of batch.
Stage 1 dessert base, 7 days: vanilla absolute 1.40 g (2.8%), tonka bean absolute 1.40 g (2.8%), almond extract 1.00 g (2.0%, sweet nut, not carrier oil); middle: coffee extract 1.50 g (3.0%, bitter), cacao absolute 1.00 g (2.0%, dark). Add 30.00 g perfumer's alcohol in clean glass, seal, shake 30 sec, macerate cool/dark, shake daily.
Stage 2 bright heart: fold in tuberose absolute 1.40 g (2.8%) and jasmine sambac absolute 1.30 g (2.6%) with remaining 10.00 g alcohol (40.00 g, 80.0% total). Concentrate 10.00 g; total 50.00 g, 100%. Cure 14 more days (21 total), shake every other day, rest 48 h, filter once if cloudy, bottle, label date+ingredients.
Safety: cosmetic-grade only; never exceed supplier maximum (if lower, cut that material, top up alcohol). No heat/water; away from flame/eyes, not broken skin. Patch test inside elbow 24 h; stop if red/itchy."""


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
