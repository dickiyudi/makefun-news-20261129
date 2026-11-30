[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/dickiyudi/makefun-news-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/dickiyudi/makefun-news-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

# World News in One Image — 29 November 2026

A program that writes one front-page image summing up the world news of
Sunday 29 November 2026. Built for the make.fun bounty
[Sum up 29 November's world news in one image](https://make.fun/bounty/news-image-20261129).

## The six stories

1. **SPAIN VOTES (lead)** — The PP wins the most seats; with Vox it clears
   a majority (191–197 seats vs the 176 needed). Vox would enter national
   government for the first time since Franco.
2. **GAZA** — An Israeli strike kills two MSF watchmen at its Gaza City
   clinic; MSF's toll in Gaza since October 2023 rises to 17.
3. **AFGHANISTAN** — An explosion at a mining explosives depot beside a
   school in Kunar kills seven pupils and injures about 100.
4. **TAIWAN VOTES** — DPP takes 10 of 22 posts, KMT 11; DPP wins Taichung
   after eight years, KMT holds Taipei; the nuclear-power referendum passes.
5. **OPENAI v APPLE** — OpenAI countersues Apple over alleged trade-secret
   theft and supplier pressure; Apple denies it; trial set for July 2027.
6. **MIKE LOVE, 85** — Beach Boys co-founder, the voice of "California
   Girls" and "Surfin' USA", dies on Saturday, aged 85.

## How it works

- `make_image.py` draws the front page with Pillow (1024×1024 PNG,
  deterministic — the same bytes on every run).
- `main.py` copies the pre-rendered `image.png` next to it to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`).

Run it:

```sh
python3 make_image.py   # regenerate image.png
python3 main.py         # write entry.png to /output
```

## Licence

MIT — see `LICENSE`.
