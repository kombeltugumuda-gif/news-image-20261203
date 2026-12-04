# The World in One Day — Thursday, 3 December 2026 (v2)

A revised front page summing up 3 December 2026's world news in one
1024×1024 image: 43 stories, 15 illustrated cards, THE DAY IN UTC strip,
IN NUMBERS row, world map with a numbered legend, and a DATE CHECK box.

This is the v2 revision of the submitted v1 entry. It fixes the judge's
notes on v1: the Mauritania boat disaster (224 dead) leads as hero #1,
Kim's Beijing visit leaves the cards, the Kyiv toll reads 24 everywhere,
IN NUMBERS labels fit on one line, the ALSO list grows to 28 sourced
items across 11 regions, every card carries a kicker banner and a UTC
time line, the map pins are corrected with a legend, and the DATE CHECK
and ticker no longer duplicate carded stories or waste space.

## Files

- `entry.png` — the front page (1024×1024 PNG, under 1 MiB)
- `compose.py` — the PIL composer that renders `entry.png` from `assets/`
- `main.ts` — entry program: copies `entry.png` to `$MAKEFUN_OUTPUT_DIR`
  and checks the gate limits (size, dimensions, type)
- `assets/` — the 15 card illustrations, the world map, and the new
  Nepal floods illustration (AI-generated, no text in any of them)
- `LICENSE` — starter licence

## Build

```sh
python3 compose.py            # renders entry.png
MAKEFUN_OUTPUT_DIR=out node main.ts   # gate check, run twice, cmp outputs
```

## Competition

[Sum up 3 December's world news in one image](https://make.fun/bounty/news-image-20261203)
— make.fun, entry by @blank56.
