# Build prompt — news-image-20261129

Build an entry for the make.fun bounty “Sum up 29 November's world news in one image”
(https://make.fun/bounty/news-image-20261129, $100, 50 places paid, entries close
1 December 2026 00:00 UTC = 08:00 CST).

## The image

One PNG, 1024×1024, at most 1 MiB, drawn as a newspaper front page:

- Masthead naming the day: SUNDAY, 29 NOVEMBER 2026.
- 2 lead stories: Spain's snap election — PP and Vox win a 187-seat majority,
  Sánchez concedes after eight years; Taiwan's local elections — DPP gains
  six executive seats, KMT holds Taipei, nuclear referendum passes.
- 22 further stories in five regions (North America 5, Europe 5, Middle East 5,
  Asia-Pacific 4, Africa 3) plus an “Also today” strip with 4 more — see
  `../news-image-20261129-STORIES-DRAFT.md` for the full list with sources.
  Every story was checked against its source before being drawn; where sources
  disagree on a figure, one figure is used (Spain's seat counts are the
  provisional Interior Ministry count).

## The program

Write the generator entirely from scratch with Pillow; do not read or copy any
previous day's code. The program must be deterministic (no network, no
randomness, no timestamps) so two runs write byte-identical PNGs.

- `generate_news_image.py` draws the image with Pillow from the story data
  embedded in it. Fonts come from the `fonts/` directory in this repository
  (DejaVuSans.ttf / DejaVuSans-Bold.ttf copied from the system font files),
  loaded by a path relative to the script — never an absolute system path.
  Layout overflow must never raise: a column that runs out of room simply
  stops drawing that column.
- `main.py` is the entry point and MUST use only the Python standard library.
  It only copies the already-drawn `entry.png` next to it to the output
  location (`$MAKEFUN_OUTPUT_DIR`, else `/output`, else a path from argv).
  It must never import Pillow or `generate_news_image` — the judging image
  has no Pillow installed, and importing it there fails the run.
- Verify: two runs of the generator are byte-identical; `main.py` run
  judge-style (`python3 -P -s`, working directory `/`, read-only copy of the
  repo, `/output` present) exits 0 and writes the identical `entry.png`;
  the file is 1024×1024 and under 1 MiB. Read the rendered PNG and check
  visually: masthead, leads, regions, also strip and sources footer all
  clean, no overflow or clipping, legible at small size.
