[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Revaaa28/makefun-news-image-20261128-v4/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Revaaa28/makefun-news-image-20261128-v4/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# The Saturday Ledger — news-image-20261128 (v4)

One image summing up Saturday 28 November 2026's world news, built for the
make.fun bounty [news-image-20261128](https://make.fun/bounty/news-image-20261128).

**39 stories · 12 regions · 18 fields · 13 drawn scenes** — one hero
(Taiwan's local elections, with a 22-square seat chart and the referendum
count), a pinned world map, twelve uniform numbered scene-cards, a stat
strip, 26 ALSO briefs with sources, a DATE CHECK strip naming the other
days' stories that were left out, and a HOW SURE footer defining the
confidence chips (OFFICIAL / CONFIRMED / REPORTED / CLAIM).

## How it runs

- `draw.py` renders the page locally with PIL at 2048×2048 and downscales
  to the shipped 1024×1024 `entry.png` (deterministic, no network).
- `main.py` is the grader entrypoint: Python 3.13, standard library only.
  It copies the bundled `entry.png` to `/output/entry.png`.

## Facts

Every figure is wire-sourced; per-story sources and dating notes are in
[news-notes.md](news-notes.md). Claims are labelled as claims on the page
itself (e.g. Russia's 1,246-drone figure), and Friday/Thursday stories are
excluded on-page in the DATE CHECK strip rather than carried as Saturday
news.

## License

MIT — see [LICENSE](LICENSE).
