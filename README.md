[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Mitselwixel/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Mitselwixel/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

# 6 December 2026 — World News in One Image

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://github.com/Mitselwixel/news-image-20261206)

A single 1024×1024 infographic summing up Sunday 6 December 2026's world news — seven major stories, one image.

## What the image shows

| # | Story |
|---|-------|
| 1 | **Fort Hood execution** — Ex-Army Maj. Nidal Hasan executed by firing squad at Fort Hood, 17 years after killing 13 people in the 2009 massacre. (AP) |
| 2 | **China tunnel fire kills 26** — A truck fire in an expressway tunnel in Fujian province kills 26 people. (AP / Reuters) |
| 3 | **Pakistan mine attack** — Militants storm the Reko Diq mine in Balochistan, killing eight and seizing hostages, including Australian nationals. (Reuters / AP) |
| 4 | **Saudi coalition strikes Houthis** — Saudi-led coalition hits Houthi targets after a missile aimed at Riyadh is intercepted. (Reuters) |
| 5 | **U.S. F-16 down near Hormuz** — A U.S. F-16 goes down over the Strait of Hormuz; the pilot is rescued by an unmanned Navy boat. (Reuters / U.S. CENTCOM) |
| 6 | **600,000 Russian troops killed** — The UK spy chief says more than 600,000 Russian troops have been killed in Ukraine since the full-scale invasion. (AP) |
| 7 | **Kim Jong Un in Beijing** — North Korea's Kim arrives by armored train for his first state visit to China, holding talks with President Xi Jinping. (AP / Reuters) |

Headlines verified against AP and Reuters reporting on 6 December 2026; sources are credited in the image footer.

## How main.py works

`main.py` is **stdlib-only** — it imports nothing beyond Python's standard library (no Pillow, no third-party packages). It simply copies the pre-rendered `entry.png` from the repository directory into the grader's output directory (`OUTPUT_DIR`, default `/output`) using `shutil.copyfile`. The image itself is generated at build time by `render.py`, which `main.py` never imports.

## Build / run

```bash
# Regenerate the infographic (build time only; needs Pillow)
python3 render.py

# Run the graded entry
python3 main.py            # writes /output/entry.png
OUTPUT_DIR=/tmp/out python3 main.py   # custom output dir
```

## Files

- `main.py` — stdlib-only entry point (copies `entry.png` to `/output`)
- `render.py` — build-time infographic generator (Pillow)
- `entry.png` — the 1024×1024 infographic
- `README.md`, `BUILD_LOG.md`, `LICENSE`, `.makefun/owner.json`

## License

MIT — see `LICENSE`.
