#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Kitchen Perfumery: Santal 33, weighed out on a kitchen scale.

A 100 gram inspired-by batch: the concentrate is built note by note
(top, heart, then base) and cut to a wearable strength with
perfumer's alcohol. Running this writes the formula as entry.txt.
"""

# Each note carries its weight in grams, so the batch can be checked
# arithmetically before anything is poured.
TOP = [("cardamom essential oil", 0.9)]
HEART = [
    ("iris (orris) fragrance oil", 1.4),
    ("violet fragrance oil", 0.8),
    ("cypriol oil (dry papyrus note)", 0.9),
]
BASE = [
    ("sandalwood fragrance oil", 8.5),
    ("cedarwood essential oil", 3.2),
    ("leather fragrance oil", 1.7),
    ("ambroxan powder", 1.6),
]
ALCOHOL_G = 81


def _row(label, notes):
    parts = ", ".join(f"{name} {grams}g" for name, grams in notes)
    return f"{label}: {parts}"


def formula():
    concentrate = sum(g for _, g in TOP + HEART + BASE)
    assert round(concentrate, 1) == 19.0, concentrate
    assert round(concentrate + ALCOHOL_G, 1) == 100.0
    lines = [
        "Inspired-by Santal 33, 100g batch (19% dilution: 19g "
        "concentrate + 81g perfumer's alcohol)",
        "",
        _row("Top", TOP),
        _row("Heart", HEART),
        _row("Base", BASE),
        "",
        "Mixing: weigh on a 0.1g scale into a clean glass bottle. Add "
        "the alcohol first and stir in the ambroxan until fully "
        "dissolved. Add base notes, swirl; then heart notes; cardamom "
        "last so its warm spice stays bright. Cap and shake 30 seconds.",
        "Maceration: rest cool and dark 3 weeks, shaking gently daily; "
        "the sandalwood turns creamy, leather softens, and the dry "
        "papyrus-cedar edge settles. Then bottle and wear.",
        "Wear: creamy sandalwood, powdery iris, dry woods, soft leather.",
        "Safety: patch-test first — one dab inside the elbow, wait 24 "
        "hours, do not use if red or itchy. Keep away from eyes, "
        "flames, children and pets; never apply to broken skin.",
    ]
    return "\n".join(lines)


def main():
    import os

    text = formula()
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-1000")
    folder = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = os.path.join(os.getcwd(), "output")
        os.makedirs(folder, exist_ok=True)
    dest = os.path.join(folder, "entry.txt")
    with open(dest, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"kitchen perfumery: wrote {dest} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
