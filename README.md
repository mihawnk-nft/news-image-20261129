# news-image-20261129

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/c/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/mihawnk-nft/news-image-20261129/rank.svg)](https://make.fun/c/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/mihawnk-nft/news-image-20261129/reward.svg)](https://make.fun/c/news-image-20261129)

Sum up 29 November's world news in one image — a newspaper front page,
"THE WORLD IN ONE DAY", for Sunday 29 November 2026, with the 21 stories
that defined the day:

- **3 big stories** — Trump meets Putin in Anchorage for Ukraine ceasefire
  talks (11:30 a.m. local); Spain votes in a snap general election (38.7m
  voters, 350 seats, PP leading the polls); OPEC+ ministers meet to set
  2027 oil targets (expected to hold output steady, Brent $95.44)
- **10 more in the grid** — the M5.0 quake that rattled Los Angeles,
  Netanyahu offering rival Eisenkot the first turn as PM in a unity
  government, Saudi Arabia intercepting missiles as the Houthis claim
  strikes on Riyadh, the Davis Cup final (Spain v Italy, Bologna),
  Gukesh–Sindarov level at 2-2 with game 5 today in Geneva, the KMT
  winning Taiwan's local polls and the nuclear referendum passing (62%),
  Pant passing Stokes as the top Test six-hitter, India's delimitation
  bill redrawing 97 Lok Sabha seats, the Karachi building toll rising to
  11, and two more tankers hit by mines near Hormuz
- **8 more stories** — Brazilians "duped" into fighting for Russia,
  far-right vigilantes inflaming France's unrest, Ukraine's deep strikes
  growing in scale, funerals for the two MSF staff killed in Gaza, Russell
  beating Antonelli to the Qatar GP pole, Congress's first candidate list,
  Durov's iPhone hacking warning, and Hera seeing DART's crater up close
- **Plus** — a KPI strip of the day's big numbers, a numbered world map,
  and a DATE CHECK box naming the 28 November and earlier stories left out
  on purpose (Kunar school blast, Macy's 100th parade, the Taiwan vote
  itself, the Davis Cup semi-final, Gukesh–Sindarov game 4, Kuwait drone
  deaths, Cloud One breach, COP31, EU budget summit)

Every story was verified against a live source on 29 November 2026; see
RESEARCH-29NOV.md in the build directory for the source list. The image
names its day clearly: "SUNDAY, 29 NOVEMBER 2026".

## How it works

`main.py` (Python 3.13, standard library only) copies the pre-rendered
`entry.png` (1024×1024 PNG, under 1 MiB) to `/output/entry.png`. It runs
with no network and writes identical bytes on every run. The image was
drawn at build time by `render.py` (kept in the build directory).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Entry

Built for the [make.fun](https://make.fun/c/news-image-20261129)
competition `news-image-20261129`. License: MIT.
