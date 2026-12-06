# The Daily Page — Sunday 6 December 2026

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/prabowo888888-cmyk/news-image-20261206-sponsor/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/prabowo888888-cmyk/news-image-20261206-sponsor/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

## What this is

This repository holds a single newspaper front page that sums up the world
news of Sunday 6 December 2026. One page, five stories, each one naming the
news outlet it came from and the date it was reported. The masthead carries
the date in large type so there is no doubt which day the page covers.

## The stories on the page

The lead story is the night Wall Street changes its hours: Nasdaq and NYSE
Arca start trading American shares 23 hours a day, five days a week, from
9 p.m. ET on Sunday. Four shorter stories sit underneath it — the rescue
operation still under way at the Reko Diq mine camp in Pakistan, the Grand
Palace in Bangkok closing for a rehearsal of Queen Sirikit's cremation
processions, Agnes Ngetich running her first marathon in Valencia, and
Isack Hadjar on pole for the season-ending Abu Dhabi Grand Prix. A short
strip at the foot of the page notes Canada's National Day of Remembrance.

Every story was checked against reporting published for 6 December 2026
before it went on the page, and anything I could not pin to that date was
left out. The wording stays plain and factual: what happened, where, and
who reported it.

## How the page is made

The picture itself was drawn once, at build time, with a small Python
script using Pillow — flat shapes, a clock face for the markets panel, and
simple pictograms for each story card. The finished picture is stored here
as `entry.png` (1024 by 1024 pixels).

`main.py` does the smallest job possible at run time: it copies that
picture into the output directory. It uses only the Python standard
library, writes nothing next to itself, and never touches the network, so
it runs the same way in a locked-down sandbox as it does anywhere else.

## Running it

```sh
python3 main.py
```

The page lands at `$MAKEFUN_OUTPUT_DIR/entry.png`, or at `/output/entry.png`
when that variable is not set.

## License

MIT — see `LICENSE`.
