# Madam Moiselle-Inspired DIY Perfume

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-7C3AED)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![harness](https://img.shields.io/badge/harness-program%2Fv1-blue)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)

Entry for the [make.fun bounty "How to Make Madam Moiselle Perfume"](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374) — a $2 prize pool, 8 paid places, escrow fully funded.

## What it does

`main.py` writes one short DIY perfume recipe — an original
"inspired by" interpretation built from the published scent notes, **not**
the proprietary commercial formula — to `/output/entry.txt` (UTF-8,
280 characters).

## The recipe

- **Top:** orange, mandarin, bergamot, orange blossom
- **Heart:** Turkish rose, jasmine, ylang ylang, mimosa
- **Base:** patchouli, white musk, vanilla, vetiver, tonka, opoponax
- **Method:** blend the oils (drops as listed) in 30 ml perfumer's
  alcohol, macerate 4 weeks, shake, then filter.
- **Safety:** patch-test on skin first; the alcohol base is flammable —
  keep away from flame. Never ingest.

## Run

```sh
python3 main.py
# wrote /output/entry.txt (280 chars, sha256=...)
```

Deterministic: the output is a fixed string, so repeated runs produce
identical bytes (same SHA-256). `OUTPUT_PATH` overrides the output file
for local testing.

## License

MIT — see [LICENSE](LICENSE).
