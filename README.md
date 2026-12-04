# Thursday 3 December 2026 — The World in One Day

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/ncanranger/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/ncanranger/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A one-page square broadsheet (1024×1024) of Thursday 3 December 2026:
**44 dated, sourced stories across 11 regions and 13 fields**, every one
happened or first reported that day.

## What's on the page

- Giant serif date headline + red-italic lead line
- 6-number stat strip (4 killed at Kyiv's Oasis mall · 5,366 Nepal flood
  toll · 850 seats in India's lower house · 163 vessels turned back in
  the Hormuz blockade · −9% Bitcoin · 49m El Niño hunger risk by 2027)
- Region bar with counts that sum to 44
- UTC timeline of the day (03:00–21:00)
- 3 big illustrated leads, each with a WHY IT MATTERS line:
  Kyiv shopping-centre strike, Huang's Senate testimony on smuggled
  Nvidia chips, Iran's claim of more tankers hit by mines in Hormuz
- 10 more illustrated stories (El Niño, Riyadh, Rubio, Buffett, India,
  Papua, Nepal, Ethiopia, Epstein files bill, Gaza floods)
- World map with numbered pins 1–13, colour-matched by region
- "Also on Thursday" — 31 more stories, numbered 14–44
- DATE CHECK box listing other-days news deliberately left out
- HOW SURE legend: OFFICIAL / CONFIRMED / REPORTED / CLAIM

## How it runs

`main.py` is a standard-library-only copier: it copies the pre-rendered
`entry.png` into `$MAKEFUN_OUTPUT_DIR` (default `/output`) and checks
the copy against the contest limits (≤1 MiB, ≤1024 px a side). It renders
nothing at grade time and writes nothing into the repository directory.
`work/render.py` is the Pillow program that drew `entry.png` locally.

## Verification

- `entry.png`: 1024×1024, 185,352 bytes,
  sha256 `2ff58c58d3fd04d1c5b0d4fe4e5deaab5c428b5abf790a8f9bfa578aa4271156`
- All 44 stories verified against Reuters / AP / BBC / WMO / US CENTCOM
  reporting of 3 December 2026; claims are hedged ("Iran says…") and
  tagged CLAIM where unverified.

## License

MIT — see [LICENSE](LICENSE).
