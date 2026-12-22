#!/usr/bin/env python3
"""Good Girl, Inspired: a kitchen perfumery recipe.

Writes one short recipe (at most 1000 characters) to entry.txt in
MAKEFUN_OUTPUT_DIR when set, else /output when writable, else ./output.
The recipe uses only the public Good Girl notes: almond, coffee,
tuberose, jasmine sambac, tonka bean, cacao and vanilla.
"""
import os
from pathlib import Path

# 100 g batch on purpose: every scent amount is a clean 0.5 g step that
# an ordinary kitchen scale can weigh honestly, and the amounts sum to
# exactly 100.0 g at 15% scent strength. Halving gives a 50 g trial.
INGREDIENTS = [
    ("perfumer's alcohol", 85.0),
    ("almond", 2.5),
    ("coffee", 2.0),
    ("tuberose", 3.5),
    ("jasmine sambac", 2.5),
    ("tonka bean", 1.5),
    ("cacao", 1.5),
    ("vanilla", 1.5),
]

ENTRY = """Good Girl, Inspired — 100 g kitchen batch
Why 100 g? Every amount is a 0.5 g step a kitchen scale can weigh; halve all numbers for 50 g.
Use cosmetic-grade fragrance oils named for each note, never food flavouring. Weigh into an amber glass bottle: perfumer's alcohol 85.0 g; almond 2.5 g; coffee 2.0 g; tuberose 3.5 g; jasmine sambac 2.5 g; tonka bean 1.5 g; cacao 1.5 g; vanilla 1.5 g (15% scent, 100.0 g total).
Order matters: alcohol first, then tonka, cacao, vanilla; swirl 30 seconds. Add tuberose and jasmine, then almond and coffee last so the opening stays bright. Cap, shake 20 seconds.
Macerate 14 days in a dark cupboard; shake 10 seconds daily for 7 days, then leave still. Rest 48 hours; filter through a coffee filter only if cloudy. Label name and date.
Patch-test one spray inside the elbow; wait 24 hours, stop if it itches, burns or reddens. Flammable: keep from flame, eyes, children, broken skin; never ingest. If coffee shouts, next batch move 0.5 g from coffee to vanilla.
"""


def check_recipe() -> None:
    total = sum(grams for _name, grams in INGREDIENTS)
    assert abs(total - 100.0) < 1e-9, total
    scent = total - INGREDIENTS[0][1]
    assert abs(scent - 15.0) < 1e-9, scent
    for name, grams in INGREDIENTS:
        assert grams > 0 and abs(grams * 2 - round(grams * 2)) < 1e-9, name
        assert f"{grams:.1f} g" in ENTRY, name
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    for note in ("almond", "coffee", "tuberose", "jasmine sambac",
                 "tonka bean", "cacao", "vanilla"):
        assert note in ENTRY, note


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    root_output = Path("/output")
    if root_output.is_dir() and os.access(root_output, os.W_OK):
        return root_output
    return Path("output")


def main() -> None:
    check_recipe()
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(ENTRY, end="")
    print(f"[{len(ENTRY)} characters written to {target}]")


if __name__ == "__main__":
    main()
