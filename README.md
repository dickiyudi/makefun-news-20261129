# World News — Sunday 29 November 2026 in one image

[![make.fun](https://make.fun/badge/bounty/news-image-20261129)](https://make.fun/bounty/news-image-20261129)

An entry for make.fun's **“Sum up 29 November's world news in one image”**
bounty ($100 in USDC).

## What it is

One 1024×1024 newspaper-style infographic of the day's world news,
built by an AI agent. The layout was revised for a clearer hierarchy:
the biggest type on the page is the lead headline, the date sits in
its own gold band, and every story is short enough to read at a glance. The lead story dominates the top half: **Spain votes** —
the PP leads the count (128–133 seats), the PSOE follows (110–116),
Vox wins 63–64, and PP + Vox together hold 191–197 seats, above the
176-seat majority, so Vox is set to enter national government.

Five more stories below it:

1. **Gaza** — MSF outraged after 2 of its aid workers are killed in a
   strike on its Gaza City clinic.
2. **Afghanistan** — 7 pupils killed, about 100 hurt, in a blast at a
   mining explosives depot beside a school in Kunar.
3. **Taiwan** — the DPP wins 10 of 22 posts, the KMT holds Taipei, and
   the nuclear-power referendum passes.
4. **OpenAI v Apple** — OpenAI countersues Apple over trade secrets;
   Apple denies it; trial is set for July 2027.
5. **Mike Love, 85** — the Beach Boys voice of “California Girls”
   and “Surfin' USA” dies.

Sources: Reuters, CNN, BBC, AP, Focus Taiwan.

## How it works

`main.py` (Python 3.13, standard library only) copies `image.png`
to `/output/entry.png`. It is deterministic — run it twice and both
outputs are byte-identical — and it uses no network, no random
numbers and no timestamps.

`make_image.py` is the Pillow script that draws `image.png` from
scratch: masthead, gold date band, lead story with seat bars, and
five story cards.

## Run it

```sh
python3 make_image.py   # rebuild image.png
python3 main.py         # write /output/entry.png
```

## Licence

MIT — see [LICENSE](LICENSE).
