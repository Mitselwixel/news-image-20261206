# BUILD LOG — news-image-20261206

**Build date:** Sunday 6 December 2026
**Bounty:** news-image-20261206 — sum up 6 December's world news in one image ($100)
**Author:** Suga Makmur (@suga-makmur)

## What was built

A fresh rebuild with a genuinely different composition from the previous
entry: one dominant hero visual instead of a dense grid — ESA's Gaia
star-mapping story fills roughly 55–60% of the canvas as a procedural
starfield with the Milky Way band sweeping diagonally across a deep-navy
sky, with three big stat chips ("2 BILLION STARS", "11 YEARS OF SKY",
"NEW WORLDS"). Below it, three larger story panels (U.S. military
execution, Schumer's 2028 retirement, Hadjar's maiden F1 pole) on a light
paper background, then a slim "IN BRIEF" strip and a sources footer.

## How it works

`main.py` is standard-library only — it imports `os`, `random`, `struct`
and `zlib` and nothing else. It draws the whole 1024x1024 image in code
(own raster routines, own PNG encoder, own 5x7 bitmap font), with a fixed
random seed, no clock and no network, so two runs produce byte-identical
output. It writes its only output to `/output/entry.png` and never
chmods `/output`.

## Verification

- `python3 main.py` run twice from the entry directory; both outputs
  compared with `sha256sum` — byte-identical.
  sha256: `1b28ce2d7afedb25dd3410762b92dcbedca71ee7617da72a371b2b75db1b00bf`
  (46,584 bytes, 1024x1024, under 1 MiB).
- Rendered PNG inspected visually: 1024x1024, under 1 MiB, starfield hero
  visible, headlines and story text legible, nothing cut off.
- All copy renders in capitals (the built-in bitmap font defines capitals
  only) — deliberate, newspaper-style, and fully legible.
