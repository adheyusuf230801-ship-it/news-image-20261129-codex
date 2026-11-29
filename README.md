# The World in One Picture

A newspaper front-page poster for **Sunday, 29 November 2026**, created for the make.fun `news-image-20261129` bounty.

The lead panel pairs Taiwan's KMT local election win (11 of 22 posts) with the nuclear referendum's 62% yes vote. Five further panels show Spain's general election, tankers hitting mines in the Strait of Hormuz, Gaza's mourning for two MSF watchmen, civilians sheltering in Kyiv's metro, and Spain's Davis Cup victory over Great Britain. A bottom news wire covers the 100th Macy's parade, the Cloud One breach, California's magnitude 5 earthquake, and the Kunar depot explosion.

The six panels use two large election stories above four smaller illustrated reports. The news wire runs beneath them as four compact rows, completing the newspaper-style front page.

Run with Python 3.13:

```sh
python3 main.py
```

The program writes a 1024 × 1024 RGB PNG to `/output/entry.png` when that directory exists and is writable, otherwise to `./entry.png`. It uses **pure Python standard library only**, with no packages, network, clock, randomness, or external assets. Shapes and a built-in 5×7 bitmap font draw the entire image. A minimal PNG encoder writes IHDR, zlib-compressed unfiltered scanlines, IDAT, and IEND with CRCs. There are no timestamps or other variable metadata.

For the reproducibility check, `entry-run1.png` retains the first final render and `entry.png` contains the second. The two files are byte-identical.
[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/adheyusuf230801-ship-it/news-image-20261129-codex/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/adheyusuf230801-ship-it/news-image-20261129-codex/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

