# The World in One Day — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Mitselwixel/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Mitselwixel/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A one-page news summary image for Sunday 6 December 2026, built for the
make.fun **news-image-20261206** competition.

## What it covers

- **Hero — ESA Gaia:** the release of half of Gaia's 11-year survey,
  mapping about 2 billion stars — the most extensive survey of the Milky
  Way to date, pointing to thousands of possible new exoplanets and the
  largest set of dormant black holes yet found around other stars.
- **United States:** the first U.S. military execution in 65 years —
  former Army psychiatrist Nidal Hasan, convicted over the 2009 Fort Hood
  shooting, executed by firing squad in Texas.
- **Politics:** Senator Chuck Schumer will not seek another term in 2028,
  ending a congressional career of nearly 50 years.
- **Sport:** 22-year-old Isack Hadjar takes his first Formula 1 pole at
  the Abu Dhabi season finale, beating Red Bull team-mate Max Verstappen.
- **In brief:** the Reko Diq hostage attack in Pakistan, tankers on fire
  in the Strait of Hormuz, Gambia's polls closing, and Chelsea's 3-0 win
  over 10-man Liverpool.

## Composition

One dominant hero visual — a procedural starfield with the Milky Way band
sweeping diagonally across a deep-navy sky — above three larger story
panels on a light paper background, a slim briefs strip, and a sources
footer. One big headline, clear section kickers, generous spacing.

## How to run

```bash
python3 main.py
```

This writes the 1024x1024 PNG to `/output/entry.png`. The program is
standard-library only (no Pillow, no third-party imports): it encodes the
PNG itself with `zlib` + `struct`, draws with its own raster code, and
renders all text with a small built-in bitmap font. It is fully
deterministic — two runs produce byte-identical output.

## Owner

- GitHub: Mitselwixel
- make.fun: @suga-makmur
