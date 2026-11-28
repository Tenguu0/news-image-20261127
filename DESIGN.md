# DESIGN.md — "The World in One Page", Friday 27 November 2026

## Format
Newspaper front page, one 1024x1024 PNG, same proven house format as
news-image-20261124 ("The World in One Page"): masthead + date,
lead story with a big picture, rows of story panels each with its own
small matching illustration, MEANWHILE strip, sources line. Fresh
build in this session — all code written here, no prior entry's code
copied.

## Why this layout (judge criteria, in order)
1. **One day, named:** masthead "THE GLOBAL HERALD" + date line
   "FRIDAY, 27 NOVEMBER 2026" huge and unambiguous; every story is a
   specific event of 27 Nov (see NEWS.md; DATE CHECK box on the page).
2. **Selection and breadth:** 9 illustrated panels + markets strip +
   5-item MEANWHILE strip = 15 dated items across 10 regions and
   8 fields (conflict, diplomacy, politics, health, justice, weather,
   tech, sport, markets, disaster).
3. **It reads:** biggest type carries the news (lead headline 52,
   row headlines 30/22/20); every story has its own picture; region
   kicker on every panel.
4. **Faithful:** one-sided claims hedged on the page — Iran's tanker
   claim is NOT stated as fact (not on the page at all); the USAF
   hack is tagged REPORTED; Ebola figures tagged THU DATA; the
   Pacific Archer / Jazan strikes tagged THU, ANNOUNCED FRI.
5. **Craft:** one clear composition, flat colours, no artefacts;
   headlines stay legible at ~300 px across.

## Palette
Newsprint paper #FBF7EE, ink #161513, navy masthead #10243E, red
kickers #B42318, gold #C9A227, sky #DCE7F2, sea #7FB3D5,
grey #6B665E, green #2E7D32, orange #E07830, yellow #F2C230.

## Layout (1024x1024, margin 28, border at 16)
- Masthead band (navy) y 28–132: paper name 54 serif bold, gold
  rule, date line 22 bold: "FRIDAY, 27 NOVEMBER 2026".
- Markets strip y 136–154: "BRENT $97.71 ▲  •  GOLD $3,565  •
  SHANGHAI +3.74%  •  15 STORIES, 10 REGIONS".
- Lead y 160–352: picture left 330x192 (sea + tanker + flames +
  missile trails + refinery), text right. Kicker "GULF • GULF OF
  OMAN & SAUDI ARABIA", headline 52 "GULF ON EDGE", deck 18 (3–4
  lines: Pacific Archer disabled, Jazan refinery hit 1 killed,
  Tehran vows Hormuz shut), red sub-line "BRENT $97.71 AS OIL JUMPS".
- Row 2 (2 cols) y 364–524: EU NO DEAL (empty chairs + €45BN
  banner) | UKRAINE 155 DRONES (drone silhouettes over a dark sky).
- Row 3 (3 cols) y 536–686: GAZA 10 KILLED (building + smoke) |
  EBOLA 12,021 CASES (virus pictogram) | NZ DEADLOCK 65–65
  (parliament + hung scales).
- Row 4 (3 cols) y 698–838: KENYA CULT GUILTY (courthouse + gavel) |
  AMERICA STORM + HACK (storm cloud + lightning, deck covers both) |
  CRICKET ENGLAND LEAD 2–1 (bat, ball, stumps, 5–12).
- MEANWHILE y 850–1000: header "MEANWHILE" + DATE CHECK box line,
  5 one-line items (Spain votes Sunday; Karachi 7 dead 14 missing;
  Indonesia mine flood 13 dead; Egypt tanker fire 31 dead; Myanmar
  defies ICJ order), sources line (AP, Reuters, WSJ, BBC, Xinhua,
  ESPNcricinfo, Electoral Commission NZ).

## Pictograms (all procedural PIL, flat colours)
Ship + flames (lead), empty chairs + € banner (EU), drones in sky
(Ukraine), damaged building + smoke (Gaza), spiked virus ball
(Ebola), parliament dome + 65–65 scales (NZ), courthouse + gavel
(Kenya), storm cloud + lightning bolt (USA), cricket bat + ball +
stumps (sport). No leader likenesses, no garbled text in pictures.

## Determinism
No network, no randomness, no clock in the shipped program.
build_page.py draws the PNG; main.py (repo root) copies the
repo-held entry.png to $MAKEFUN_OUTPUT_DIR/entry.png. Two runs
produce byte-identical PNGs.

## Files (target repo)
- `main.py` — stdlib-only copy program (written fresh this session).
- `entry.png` — the image the program writes (held in repo).
- `build_page.py` — the page builder (workdir + repo, for the
  record; NOT run by main.py).
- `README.md` — entry description + 3 make.fun badges.
- `LICENSE` — MIT (with SPDX line).
- `.makefun/owner.json` — claim file (account wallet).
