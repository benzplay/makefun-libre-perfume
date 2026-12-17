# SPDX-License-Identifier: MIT
"""Kitchen Perfumery: An Inspired-by Libre Recipe entry program.

Writes one short, original DIY perfume recipe inspired by Libre's
public notes to /output/entry.txt. Every ingredient is weighed in
grams for one small 10 g bottle, the amounts add up exactly, and
the text closes with one patch-test safety note. This is an
original inspired-by blend, not the proprietary formula.
"""

from pathlib import Path

ENTRY = (
    "Libre-inspired lavender perfume (original blend, one 10 g bottle). "
    "Weigh: perfumer's alcohol 8.55 g; top: lavender oil 0.20 g, "
    "mandarin oil 0.15 g, blackcurrant bud absolute 0.05 g, petitgrain "
    "oil 0.10 g; heart: lavender absolute 0.15 g, orange blossom "
    "absolute 0.18 g, jasmine absolute 0.12 g; base: musk oil 0.20 g, "
    "vanilla absolute 0.15 g, cedarwood oil 0.10 g, ambergris accord "
    "0.05 g. Steps: 1) Put the alcohol in a clean glass spray bottle. "
    "2) Add base, then heart, then top oils; cap and swirl 1 minute. "
    "3) Macerate 14 days in a dark cupboard, swirling daily, then rest "
    "2 more days before spraying. Bright lavender and mandarin over "
    "soft orange blossom, jasmine and vanilla musk. Safety: patch-test "
    "on your inner elbow, wait 24 hours, and stop if irritation occurs."
)

# Ingredient grams, in the order named in ENTRY; total is one 10 g bottle.
GRAMS = [8.55, 0.20, 0.15, 0.05, 0.10, 0.15, 0.18, 0.12, 0.20, 0.15, 0.10, 0.05]


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= 800, "gate: 1 to 800 characters"
    assert text.encode("utf-8").decode("utf-8") == text, "gate: UTF-8 text"
    assert not text.isspace(), "gate: not only white space"
    assert abs(sum(GRAMS) - 10.00) < 1e-9, "amounts add up to a 10 g bottle"
    for note in (
        "lavender", "mandarin", "blackcurrant", "petitgrain",
        "orange blossom", "jasmine", "musk", "vanilla",
        "cedarwood", "ambergris",
    ):
        assert note in text.lower(), note
    assert text.count("patch-test") == 1, "exactly one patch-test safety note"
    assert "original blend" in text, "inspired-by, not the proprietary formula"
    assert "macerate" in text.lower(), "maceration step included"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
