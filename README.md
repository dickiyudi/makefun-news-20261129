# World News — Sunday 29 November 2026, in one image

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/dickiyudi/makefun-news-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/dickiyudi/makefun-news-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the make.fun bounty
[“Sum up 29 November's world news in one image”](https://make.fun/bounty/news-image-20261129)
($100, 50 places paid; deadline 1 Dec 2026 00:00 UTC).

## What it is

A 1024×1024 newspaper-style infographic summarising six verified
stories reported on 29 November 2026. The lead story is the Spanish
election; the other five stories cover Gaza, Afghanistan, Taiwan,
the OpenAI–Apple lawsuit, and the death of Beach Boys co-founder
Mike Love. Every figure in the image comes from the sources below.

1. **Spain votes** — snap general election; the PP won the most seats
   (preliminary count: PP 128–133, PSOE 110–116, Vox 63–64). With Vox,
   the PP bloc holds 191–197 seats, above the 176 majority — Vox would
   enter national government for the first time since Franco.
2. **Gaza: MSF outraged** — two MSF watchmen killed in an Israeli strike
   on its Gaza City clinic on Friday night; MSF's toll in Gaza since
   October 2023 is now 17. Israel says the men were Hamas fighters.
3. **Afghanistan blast** — explosion at a mining explosives depot near a
   school in Kunar province killed 7 students and injured about 100,
   officials said.
4. **Taiwan votes** — the DPP won 10 of 22 city/county posts, the KMT 11;
   the DPP took Taichung after 8 years, the KMT held Taipei; a
   nuclear-power referendum passed.
5. **OpenAI v Apple** — OpenAI countersued Apple, accusing it of stealing
   trade secrets and pressuring suppliers for its AI devices. Apple
   denies it; trial set for July 2027.
6. **Mike Love, 85** — Beach Boys co-founder and frontman, voice of
   “California Girls” and “Surfin' USA”, died on Saturday, aged 85.

Sources: Reuters, CNN, BBC, Focus Taiwan, AP — reported 29 Nov 2026.

## How it works

`main.py` (Python 3.13, standard library only) copies the pre-built
image `image.png` to `/output/entry.png`, byte for byte. No network,
no randomness, no timestamps — running it twice produces identical
bytes. The image is 1024×1024 PNG, under 1 MiB.
`make_image.py` is the script that built the image (Pillow, DejaVu fonts).

## Run

```sh
python3 make_image.py   # regenerates image.png
python3 main.py         # writes /output/entry.png
```

## Licence

MIT — see `LICENSE`.
