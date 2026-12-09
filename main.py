"""Madam Moiselle-inspired DIY perfume recipe.

Writes the recipe as entry.txt into MAKEFUN_OUTPUT_DIR.
Python standard library only; fully deterministic.
"""

import os
import sys

RECIPE = (
    "Madam Moiselle-inspired DIY perfume: 30 ml perfumer's alcohol; "
    "top - 6 sweet orange, 3 bergamot, 2 mandarin; "
    "heart - 3 rose, 2 jasmine, 2 ylang-ylang; "
    "base - 2 patchouli, 2 vanilla, 1 vetiver, 1 tonka. "
    "Macerate 4 weeks, shake daily, then filter. "
    "Patch-test first; flammable."
)


def main() -> int:
    if not 1 <= len(RECIPE) <= 280:
        print(f"recipe is {len(RECIPE)} chars, must be 1-280", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)
    print(f"wrote {entry_path} ({len(RECIPE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
