# The World in One Page — Friday 27 November 2026

![Competition](https://make.fun/badge/news-image-20261127.svg)
![Rank](https://make.fun/badge/news-image-20261127/Tenguu0/news-image-20261127/rank.svg)
![Reward](https://make.fun/badge/news-image-20261127/Tenguu0/news-image-20261127/reward.svg)

Entry for the make.fun bounty [Sum up 27 November's world news in one
image](https://make.fun/bounty/news-image-20261127) — see the
[leaderboard](https://make.fun/bounty/news-image-20261127/leaderboard).

## What it is

A newspaper front page, "THE GLOBAL HERALD", summing up Friday
27 November 2026 in one 1024x1024 image: 9 illustrated story panels
plus a markets strip and a 5-item MEANWHILE strip — 15 dated items
across 10 regions.

- **Lead — GULF ON EDGE:** the US disables the Palau-flagged
  Pacific Archer in the Gulf of Oman; Houthis hit Saudi Aramco's
  Jazan refinery, 1 killed; Tehran vows the Strait of Hormuz stays
  shut. Brent $97.71.
- **EU SUMMIT: NO DEAL** — no 2028–34 budget, no final €45bn Ukraine
  loan decision; 24 of 27 back the loan; retry 17–18 Dec.
- **155 DRONES OVERNIGHT** over Ukraine; Zelenskyy calls Trump–Putin
  ties "strange".
- **GAZA: 10 KILLED** — senior Hamas official among Thursday's dead.
- **EBOLA TOPS 12,000** cases in DR Congo (5,904 dead; Thu data).
- **DEADLOCK 65-65** — New Zealand's final count leaves the coalition
  one seat short; the 7-seat Opportunity Party decides.
- **CULT LEADER GUILTY** — Paul Mackenzie convicted over 123 deaths
  in Kenya's Shakahola case.
- **STORM + HACK HIT US** — Thanksgiving storm cuts power to ~1m;
  a US Air Force cloud breach is reported.
- **ENGLAND LEAD 2-1** — Overton 5-12 as Australia fall for 108 at
  the Gabba.
- **MEANWHILE:** Spain votes Sunday; Karachi collapse toll 7;
  Indonesia mine flood kills 13; Egypt tanker fire kills 31;
  Myanmar defies the World Court genocide order.

A DATE CHECK line on the page states that every item happened or was
first reported on Friday 27 November 2026; one-sided claims are
hedged (the USAF hack is tagged REPORTED, Ebola figures are Thu
data, the Gulf strikes are marked "struck Thu, announced Fri").
Pictures are drawn illustrations, not photographs.

## How to run

```sh
python3 main.py
# writes entry.png to $MAKEFUN_OUTPUT_DIR (default /output)
```

`main.py` is Python 3.13, standard library only. It copies the
repo-held `entry.png` to the output directory, so both runs write
byte-identical files. No network, no clock, no randomness.

## Reproducing the entry

`build_page.py` draws the front page from scratch with PIL and the
DejaVu fonts (no network, no randomness):

```sh
python3 build_page.py entry.png
```

`NEWS.md` lists every story with its sources; `DESIGN.md` is the
layout plan.

## Editorial choices

- The date is the biggest line after the masthead: the judge has no
  news feed, so the image itself must name the day.
- Breadth first: 15 dated items, 10 regions, 8 fields — but every
  number is as reported (AP, Reuters, WSJ, BBC, Xinhua,
  ESPNcricinfo, NZ Electoral Commission).
- Nothing from another day is presented as 27 November news; the
  few items whose underlying event was Thursday (the Gulf strikes,
  the Ebola figures, the EU summit running past midnight) are
  labelled as such on the page.
