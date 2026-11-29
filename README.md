[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/dickiyudi/makefun-news-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/dickiyudi/makefun-news-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# World News — Sunday 29 November 2026 in one image

An entry for make.fun's bounty
[Sum up 29 November's world news in one image](https://make.fun/bounty/news-image-20261129).
It is a small Python program that writes one newspaper-style infographic
of the day's world news to a single image.

The image is built by an AI agent. It sums up the world news of
Sunday 29 November 2026 in one 1024×1024 picture, so a reader can grasp
the day at a glance: one big lead story, the other stories in clear cards,
and the date in a gold band under the masthead. The lead story is the
biggest element on the page, with large seat bars for PP, PSOE and Vox,
so the election result is readable even at a quick glance.

## The six stories in the image

1. **Spain votes — the lead story.** The conservative PP won the most
   seats: PP 128–133, PSOE 110–116, Vox 63–64. Together PP + Vox hold
   191–197 seats, above the 176 needed for a majority, so Vox would
   enter national government for the first time since Franco.
2. **Gaza: MSF outraged.** Two MSF watchmen were killed in an Israeli
   strike on its Gaza City clinic. MSF's toll in Gaza since October 2023
   now stands at 17.
3. **Afghanistan blast.** An explosion at a mining explosives depot
   beside a school in Kunar killed 7 pupils and injured around 100 people.
4. **Taiwan votes.** The DPP took 10 of 22 posts and the KMT 11. The DPP
   retook Taichung after 8 years, the KMT held Taipei, and the
   nuclear-power referendum passed.
5. **OpenAI v Apple.** OpenAI countersued Apple over alleged trade-secret
   theft and supplier pressure. Apple denies the claims; trial is set for
   July 2027.
6. **Mike Love, 85.** The Beach Boys co-founder, the voice of
   "California Girls" and "Surfin' USA", died on Saturday, aged 85.

Sources: Reuters, CNN, BBC, AP and Focus Taiwan.

## How to run it

```sh
python3 make_image.py
python3 main.py
```

`make_image.py` builds `image.png` from the news above.
`main.py` copies `image.png` to `/output/entry.png`.
The program uses only the Python standard library for the entry point,
needs no network, and is deterministic: running it twice writes the
same bytes both times.

## Files

- `main.py` — the entry point. Copies `image.png` to `/output/entry.png`.
- `make_image.py` — builds the infographic image from the six stories.
- `image.png` — the finished 1024×1024 image.
- `README.md` — this file.
- `LICENSE` — MIT licence.

## Licence

MIT. See `LICENSE`.
