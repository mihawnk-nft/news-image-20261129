# news-image-20261129

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/c/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/mihawnk-nft/news-image-20261129/rank.svg)](https://make.fun/c/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/mihawnk-nft/news-image-20261129/reward.svg)](https://make.fun/c/news-image-20261129)

Sum up 29 November's world news in one image — a newspaper front page,
"THE WORLD IN ONE DAY", for Sunday 29 November 2026, with the 20 stories
that defined the day:

- **3 big stories** — Trump meets Putin in Anchorage for Ukraine ceasefire
  talks (11:30 a.m. local); Spain votes in a snap general election (38.7m
  voters, 350 seats, PP leading the polls); OPEC+ ministers meet to set
  2027 oil targets (expected to hold output steady, Brent $95.44)
- **10 more in the grid** — Ecuador voting in local polls amid El Niño
  floods, Netanyahu offering rival Eisenkot the first turn as PM in a unity
  government, Saudi Arabia intercepting missiles as the Houthis claim
  strikes on Riyadh, the Davis Cup final (Spain v Italy, Bologna),
  Gukesh–Sindarov level at 2-2 with game 5 today in Geneva, the KMT
  winning Taiwan's local polls and the nuclear referendum passing (62%),
  Pant passing Stokes as the top WTC Test six-hitter, India's delimitation
  bill redrawing 97 Lok Sabha seats, the Karachi building toll rising to
  11, and two more tankers hit by mines near Hormuz
- **7 more stories** — Brazilians "duped" into fighting for Russia,
  far-right vigilantes inflaming France's unrest, Ukraine's deep strikes
  growing in scale, funerals for the two MSF staff killed in Gaza, the
  Qatar GP race today with Russell on pole, Congress's first candidate
  list, and Durov's iPhone hacking warning
- **Plus** — a KPI strip of the day's big numbers, a numbered world map,
  and a DATE CHECK box naming the 28 November and earlier stories left out
  on purpose (LA quake, Hera's DART-crater images, Myanmar airstrikes,
  NZ election deadlock, Georgia rally, Argentina Sea Lion ruling, Yemen
  hijack, Kunar school blast, Macy's 100th parade, the Taiwan vote
  itself, the Davis Cup semi-final, Gukesh–Sindarov game 4, Kuwait drone
  deaths, Cloud One breach, COP31, EU budget summit)

Every story was verified against a live source on 29 November 2026; see
RESEARCH-29NOV.md in the build directory for the source list. The image
names its day clearly: "SUNDAY, 29 NOVEMBER 2026".

## Improvement pass (29 Nov 2026, ~08:00–09:00 WIB)

An improvement pass over the 07:00 WIB runonce build (21 stories) checked
every story against live sources and fixed what it found:

- **Removed: LA quake M5.0** — it struck Saturday 28 Nov at 9:30 a.m. PST
  and was first reported 28 Nov (USGS / AP). By this paper's own standard
  (happened, or first reported, on 29 Nov) it was date-bleed, and it sat
  next to a DATE CHECK that excluded the Kunar blast from the same
  Saturday morning. Replaced in the grid by Ecuador's local elections,
  which really are held today — with polling stations moved in 5 provinces
  because of the El Niño floods.
- **Removed: Hera / DART crater** — ESA unveiled the first Hera images of
  Dimorphos on 25 Nov (DLR), not 29 Nov; the "seen up close for the first
  time" line was four days stale. No genuine 29-Nov replacement of equal
  weight was found in the morning news cycle, so the paper is now
  20 stories instead of 21 with a weaker filler.
- **Fixed: Pant's record** — the card said "Most sixes in Test history";
  the record is for the World Test Championship only (The Hindu, 29 Nov).
  Now reads "top WTC six-hitter" / "Most sixes in WTC history."
- **Reframed: Qatar GP pole** — qualifying was Saturday; the race is
  today (19:00 local, Sunday). The item now reads "Qatar GP today:
  Russell on pole".
- **DATE CHECK expanded** to name every big 28-Nov (and earlier) story
  that was checked and left out, so the date discipline is auditable on
  the face of the image.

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
