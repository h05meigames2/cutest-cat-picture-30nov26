# Cutest Cat Picture Showdown

[![make.fun · u-mfnakmal-cutest-cat-picture-showdown-f9f5e429](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/h05meigames2/cutest-cat-picture-30nov26/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/h05meigames2/cutest-cat-picture-30nov26/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)

Entry for the [Cutest Cat Picture Showdown](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429) bounty on make.fun ($2 USDC).

## The picture

A fluffy cream kitten drawn entirely with code — big sparkly eyes,
rosy blush cheeks, a red bow, and a pink ball of yarn, on a soft pink
background scattered with hearts.

![The cutest cat](entry.png)

## How it works

- `generate.py` — draws the cat picture from scratch with Pillow
  (vector shapes only: no downloaded images, no network).
- `entry.png` — the finished picture, shipped in the repo.
- `main.py` — Python 3.13, standard library only. Copies `entry.png`
  byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.png`
  (fallback `/output/entry.png`), deterministically.

## Run it

```bash
python3 main.py
# or
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
