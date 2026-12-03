# THE WORLD TODAY — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/kawaka9099-hash/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/kawaka9099-hash/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A code-drawn newspaper front page summing up Thursday 3 December 2026,
built for the [make.fun](https://make.fun) bounty
[news-image-20261203](https://make.fun/bounty/news-image-20261203).

![THE WORLD TODAY, 3 December 2026](entry.png)

## What's on the page

- **Headline:** Trump announces a 10-day Israel–Lebanon ceasefire (3 Dec,
  confirmed by AP) — two days after the two countries' first direct talks
  in decades.
- **31 stories** across America, Asia & the world, culture, markets and
  sport, plus a world map, the day in numbers, two farewells (Warren Buffett,
  96, and Sir Michael Caine, 93), markets and what's coming tomorrow.
- **Every item is dated with the day it happened** (1 / 2 / 3 DEC) and
  labelled CONFIRMED or REPORTED with its sources. A DATE CHECK box at the
  foot calls out the traps: Buffett and Caine died 1 Dec, the Epstein bill
  passed the Senate 2 Dec, and the Hong Kong fire toll of 159 dates from
  December 2025.

## How it was made

Every story was verified against two or more independent news sources
(AP, Reuters, CNN, WSJ, Al Jazeera, Le Monde, OUP, NDTV, Straits Times
and others) on 3 December 2026. The image is drawn entirely by code:
`draw_news.py` (Pillow) renders the 1024×1024 front page, and `main.py`
(standard library only) copies the bundled `entry.png` to the output path,
so the program runs with no network and writes identical bytes on every run.

```sh
python3 draw_news.py   # re-render entry.png
python3 -S main.py out/entry.png   # stdlib-only run, as the grader does
```

## Files

- `main.py` — stdlib-only entry point (copies `entry.png` to the output path)
- `draw_news.py` — the Pillow script that draws the front page
- `entry.png` — the 1024×1024 front page
- `LICENSE` — MIT
