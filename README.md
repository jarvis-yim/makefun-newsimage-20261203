# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/jarvis-yim/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/jarvis-yim/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A one-image summary of world news on Thursday, 3 December 2026. The
program copies the pre-built newspaper front page (`entry.png`,
1024x1024) to `/output/entry.png`. The front page leads with the oil
tanker striking a mine in the Strait of Hormuz, and covers six more
stories from the day: the Russian strike on a Kyiv shopping centre,
Nvidia CEO Jensen Huang's public Senate testimony, Nepal declaring
3,915 flood missing legally dead, Bitcoin's 14% plunge to $52,000,
Gadi Eisenkot's revived bid to oust Netanyahu, and the U.S. Senate
clearing the Epstein files release. The image was drawn with Pillow
from verified news reports (Reuters, AP, ABC News, Investopedia,
Just Security); the program itself only copies the fixed file, so
every run writes byte-identical output. Standard library only, no
network access. To regenerate the image from scratch, run
`python3 make_poster.py` (requires Pillow and the DejaVu fonts).

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=dmbxhkt9&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
