# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/lin3082899314-creator/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/lin3082899314-creator/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the make.fun bounty [“Sum up 29 November's world news in one image”](https://make.fun/bounty/news-image-20261129) — $100, 50 places paid.

## What the image shows

A single 1024×1024 newspaper front page, “THE WORLD TODAY”, dated Sunday, 29 November 2026. Two lead stories top the page — Spain's snap election, where the PP and Vox won a 187-seat majority and Sánchez conceded after eight years, and Taiwan's local elections, where the DPP gained six executive seats while the KMT held Taipei. Below them, 22 more stories are grouped by region (North America, Europe, Middle East, Asia-Pacific & Africa), plus an “Also today” strip with four further items and a sources footer.

## How to run it

The picture is drawn ahead of time with Pillow:

```bash
python3 generate_news_image.py   # renders entry.png (1024×1024)
```

The entry point that the judges run needs only the Python standard library — it copies the finished `entry.png` to the output folder:

```bash
python3 main.py                  # copies entry.png to $MAKEFUN_OUTPUT_DIR, /output, or a path you pass
```

The generator is deterministic: no network, no randomness, no timestamps, so two runs produce byte-identical PNGs. Fonts (DejaVu Sans, regular and bold) live in `fonts/` and are loaded by a path relative to the script.

## Files

- `entry.png` — the finished front page
- `generate_news_image.py` — the Pillow program that draws it
- `main.py` — standard-library-only entry point (copies `entry.png` to the output directory)
- `fonts/` — DejaVu Sans fonts used by the generator

---

Built for [make.fun](https://make.fun/?ref=xem8s27j) — create your own bounty entries with ref `xem8s27j`.
