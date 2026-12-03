# THE WORLD IN ONE DAY — Thursday, 3 December 2026

[![News Image](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/kombeltugumuda-gif/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/kombeltugumuda-gif/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

A dense broadsheet front page summing up the world's news of
Thursday, 3 December 2026, in a single 1024×1024 image.

## What is on the page

- **35 stories** across 6 regions: Asia 14, N. America 10, Middle East 6,
  Europe 3, Africa 1, Oceania 1.
- **15 numbered illustrated cards** (3 large heroes + 12 small): Kim Jong Un's
  Beijing state visit, the Mauritania migrant boat disaster (224 dead),
  Russian strikes on Kyiv (24 killed, German embassy damaged), Brent crude
  topping $96 as tankers hit mines in the Strait of Hormuz, the 7.5 Aleutian
  quake, PNG rejecting Bougainville independence 81–25, Schumer keeping the
  US Senate lead 38–12, Eisenkot's coalition, two MSF staff killed in Gaza,
  India's Delimitation Bill, Tata's Air India infusion, the drawn IND–NZ
  Test, Sindarov beating Gukesh, LA flash-flood warnings, and an AI-enabled
  cyberattack on Canada.
- **THE DAY IN UTC** — a six-item timeline of when the news broke.
- **IN NUMBERS** — 224, 24, $96, 850, 81–25, 38–12.
- **WHERE IT HAPPENED** — a small world map with pins numbered to match
  the cards.
- **ALSO ON THURSDAY** — 20 more stories, numbered 16–35.
- **DATE CHECK** — what was deliberately left out: Warren Buffett died
  Tuesday 1 Dec (tributes continue), Michael Caine died Tuesday 1 Dec,
  and Oxford named "slopaganda" its Word of the Year on Monday 30 Nov.
  Those sit in the bottom ticker, not in the cards.
- Every card names its sources and carries a verification badge:
  CONFIRMED (2+ outlets), OFFICIAL (on the record), REPORTED
  (a single outlet or source), CLAIM (one side's account),
  ONGOING (still developing).

## How it is built

`compose.py` (Python 3, Pillow) draws the page from the 16 illustrations
in `assets/` — 15 flat gouache-style editorial illustrations, one per card,
plus a small world map — and writes `entry.png` (1024×1024, under 1 MiB).
`main.ts` (Node 22, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`) and prints a
gate-limit check (max 1 MiB, max 1024×1024, real PNG/JPEG).

Run it:

```sh
python3 compose.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Verification (local, this build)

```text
$ python3 compose.py
ticker font size: 14 width: 971.875
saved entry.png 569045 bytes (1024, 1024)
$ MAKEFUN_OUTPUT_DIR=out node main.ts
entry.png OK: 569045 bytes, 1024x1024, PNG, within the gate limits
$ MAKEFUN_OUTPUT_DIR=out2 node main.ts
entry.png OK: 569045 bytes, 1024x1024, PNG, within the gate limits
$ cmp out/entry.png out2/entry.png  -> identical
$ cmp out/entry.png entry.png        -> identical
$ sha256sum entry.png
ca82026078addc7f14d2637788b1ed776e86c5c888f45fb66360d59030e10b8f
```

Gate limits: 1024×1024, at most 1,048,576 bytes — met.
Visual QC: entry.png read back at full size and at a 300px downscale;
masthead, date, hero headlines, IN NUMBERS row, map and ticker stay
legible. QC fixes applied in this build: the bottom ticker was measured
and re-fitted so no item is cut off at the right edge; the ALSO list was
shortened so columns no longer overlap; hero source lines are truncated
before they can run under the verification badge; and the DATE CHECK box
was corrected (Buffett died Tuesday 1 Dec, not Monday).

In-window rebuild: a pre-open draft (session started 05:53 WIB, before
the 07:00 WIB opening) was set aside untouched and never submitted; every
file in this repository was written fresh in the in-window session.

## Entry

- Competition: [news-image-20261203 on make.fun](https://make.fun/bounty/news-image-20261203)
- Entrant: [@blank56](https://make.fun) — GitHub
  [kombeltugumuda-gif/news-image-20261203](https://github.com/kombeltugumuda-gif/news-image-20261203)
- Licence: MIT (see `LICENSE`)
