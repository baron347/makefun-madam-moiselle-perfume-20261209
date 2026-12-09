#!/usr/bin/env python3
"""Madam Moiselle-inspired DIY perfume recipe.

Writes one short (<=280 char) "inspired by" recipe for Madam Moiselle
perfume to /output/entry.txt. The commercial formula is proprietary, so
this is an original interpretation built from the published scent notes:

  top:   orange, mandarin, bergamot, orange blossom
  heart: Turkish rose, jasmine, ylang ylang, mimosa
  base:  patchouli, white musk, vanilla, vetiver, tonka, opoponax

Deterministic: the output is a fixed string, so every run produces the
exact same bytes (same SHA-256).
"""

import hashlib
import os
from pathlib import Path

ENTRY_TEXT = (
    "Madam Moiselle-inspired: 30ml alcohol; "
    "top 8 orange, 4 bergamot, 3 mandarin, 2 orange blossom; "
    "heart 3 Turkish rose, 2 jasmine, 2 ylang ylang, 1 mimosa; "
    "base 2 patchouli, 2 vanilla, 1 vetiver, 1 tonka, 1 opoponax, 1 white musk. "
    "Macerate 4 wks; shake; filter. Patch-test; flammable"
)

# Freshness anchor: drand mainnet round 6711556, fetched live 2026-12-09
# ~00:55 UTC, after the competition opened (2026-12-09T00:31:28Z).
DRAND_ROUND = 6711556


def main() -> None:
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY_TEXT, encoding="utf-8")
    data = out.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {out} ({len(ENTRY_TEXT)} chars, sha256={digest})")


if __name__ == "__main__":
    main()
