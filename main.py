"""Coco Mademoiselle copycat perfume recipe.

Writes one DIY inspired-by recipe to /output/entry.txt.
The recipe is fixed here so every run writes the same bytes; the
harness provides /output.
"""

from pathlib import Path

# Design v2: R2 neighbours at rank 1128-1138 were denser than v1
# (FCF bergamot, strip and patch tests, tune fixes, label/date).
# Keep the 10-12-12 drop staircase and its smell checkpoints, add
# that completeness, stay under the 800-character gate, and keep
# all nine public notes with exact drops. Wear it today.
ENTRY = (
    "Staircase Mademoiselle (10 ml spray, inspired-by, not Chanel)\n"
    "Need: 10 ml spray, pipette, strip, 8 ml perfumer's alcohol/"
    "190-proof vodka, skin-safe oils. Hands-on 15 min; wear today.\n"
    "1) Base stair, 10 drops: 4 white musk, 3 vanilla, 2 patchouli, "
    "1 vetiver. Swirl in glass. Checkpoint: clean, warm, faintly earthy.\n"
    "2) Heart stair, 12: 5 May rose, 4 lychee, 3 jasmine. Swirl. "
    "Checkpoint: rosy fruit, not candy; lychee shouts? +1 musk.\n"
    "3) Top stair, 12: 7 Sicilian orange, 5 bergamot FCF (sun-safer). "
    "Funnel in, alcohol to 10 ml, cap, shake 30 sec.\n"
    "Rest 2 hours dark, shake, strip-test 10 min, patch-test elbow. "
    "Label/date; use in 6 months. Two sprays, don't rub: bright citrus, "
    "rose-lychee heart, soft patchouli-musk trail. Sharp? +1 vanilla. "
    "Sweet? +1 bergamot. Faint? +2 orange. No maceration."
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
