# The World in One Day — Friday 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/sularno67/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/sularno67/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Entry for make.fun bounty **news-image-20261127**: sum up 27 November's
world news in one image.

## The image

A newspaper front page titled **"THE WORLD IN ONE DAY — FRIDAY 27
NOVEMBER 2026"**, drawn with PIL (see `draw.py`). Lead story: the drone
attack in Kuwait that killed two Italian technicians, with a night-skyline
illustration. Four more stories across regions and beats, a Pacific strip,
and an "Also today" ticker.

## Verified lead stories (all first reported 27 November 2026)

| Story | Source |
|---|---|
| Drones kill two Italian Rheinmetall technicians in Kuwait; Kuwait and Italy blame Iran, Iran denies | Reuters, 27 Nov 2026 |
| Zelenskyy warns of a new Russian mass strike; Trump presses Putin to pull back | Daily Summary of World, 27 Nov 2026 |
| Thanksgiving storm cuts power to nearly a million in the US; Macy's parade postponed | Daily Summary of World, 27 Nov 2026 |
| Pablo Hernández de Cos chosen as next ECB president | 10 Things Global News, 27 Nov 2026 |
| Niger attack kills 13 soldiers in Sanam; Congo Ebola cases pass 12,000 | Daily Summary of World / 10 Things Global News, 27 Nov 2026 |
| New Zealand coalition falls one seat short of a majority (65 of 130) | Daily Summary of World, 27 Nov 2026 |
| Also today: Sanofi's $41bn Insmed buyout; AFP platform offline after a cyberattack; Hasina plans a 16 Dec return to Bangladesh; Argentina bars its central bank from printing money | Daily Summary of World / NRB, 27 Nov 2026 |

## How it runs

`main.py` copies the finished `entry.png` (1024×1024 PNG) to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`). No network, no
fonts, no third-party packages at run time, so two runs write
byte-identical output. `draw.py` is the generator that produced
`entry.png` locally with PIL; it is kept in the repo for transparency
and is not executed by the entry.
