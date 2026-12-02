# Cutest Kitten Picture Showdown — make.fun entry

[![make.fun](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/spy26/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/spy26/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

A tiny fluffy orange tabby kitten sitting inside a pastel blue teacup, a
small red ladybug perched on its pink nose, huge sparkling amber eyes looking
up cross-eyed at the ladybug — one gentle moment, 3D Pixar-style render.

Entry for the [Cutest Kitten Picture Showdown](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
competition on [make.fun](https://make.fun).

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` (Python 3.13, standard library only) validates the bundled
`kitten.png` — complete PNG/JPEG, at most 1 MiB, at most 1024×1024 — and
writes its bytes unchanged to `$MAKEFUN_OUTPUT_DIR/entry.png`. No network,
no randomness, no clock; repeated runs produce byte-identical output.

## Files

- `main.py` — entrypoint
- `kitten.png` — the entry image (1024×1024 PNG)
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
