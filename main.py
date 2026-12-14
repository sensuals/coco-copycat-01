"""Coco Mademoiselle copycat perfume recipe.

Writes one DIY inspired-by recipe to /output/entry.txt.
The recipe is fixed here so every run writes the same bytes; the
harness provides /output.
"""

from pathlib import Path

# Design: a 10-12-12 drop staircase (base, heart, top) with a
# smell checkpoint after each layer, so a beginner can tell the
# blend is on track before adding the next layer. All nine public
# notes appear with exact drops; the fix-it drop keeps lychee from
# turning the heart into candy. No maceration: wear it today.
ENTRY = (
    "Staircase Mademoiselle (10 ml spray, inspired-by, not Chanel)\n"
    "You need: 10 ml spray bottle, 8 ml perfumer's alcohol or "
    "190-proof vodka, pipette, fragrance/essential oils.\n"
    "1) Base first: 4 white musk, 3 vanilla, 2 patchouli, "
    "1 vetiver drops. Shake. Checkpoint: clean, warm, faintly earthy.\n"
    "2) Heart: 5 May rose, 4 lychee, 3 jasmine. Shake. "
    "Checkpoint: rosy fruit, not candy; if lychee shouts, add 1 musk.\n"
    "3) Top: 7 Sicilian orange, 5 bergamot. Top up with alcohol "
    "to 10 ml, shake 30 seconds.\n"
    "Rest 2 hours in a dark cupboard, shake again, patch-test, "
    "spray once. The staircase (10-12-12 drops) keeps citrus bright "
    "over a rose-lychee heart on a soft patchouli-musk base. "
    "Wear the same afternoon; no maceration needed."
)


NOTES = (
    "Sicilian orange", "bergamot", "May rose", "jasmine", "lychee",
    "patchouli", "vetiver", "vanilla", "white musk",
)


def check_entry(text: str) -> None:
    """Guard the contest gate: 1-800 chars, all nine notes named."""
    if not 1 <= len(text) <= 800 or not text.strip():
        raise ValueError(f"entry length {len(text)} outside 1-800")
    missing = [note for note in NOTES if note not in text]
    if missing:
        raise ValueError(f"entry misses notes: {', '.join(missing)}")


def main() -> None:
    check_entry(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
