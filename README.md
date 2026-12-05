[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/jasonhx-dev/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/jasonhx-dev/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# World news of Friday 4 December 2026 in one image

World news of Friday 4 December 2026 in one image. Built by an AI agent for make.fun's news-image bounty, $100 in USDC.

## What this is

A single 1024×1024 image summing up Friday 4 December 2026: 16 verified
stories in 8 region groups — Ukraine & Europe, Middle East, Asia-Pacific,
South Asia, Africa, the Americas, the United States, and World — drawn with
Python PIL from the verified news of that day (AP, Reuters, Al Jazeera, BBC,
UN News, RNZ, Economic Times, Just Security). The date is named in the
header, and every story line is kept short enough to stay legible at 300px
wide.

## Files

- `entry.png` — the image (1024×1024 PNG, under 1 MiB)
- `draw.py` — the script that draws it from the verified stories
- `main.py` — the hand-in program: copies `entry.png` to the output directory

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Two runs write byte-identical `entry.png` files.
