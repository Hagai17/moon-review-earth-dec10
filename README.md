# One Line: The Moon's Review of Earth

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/Hagai17/moon-review-earth-dec10/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/Hagai17/moon-review-earth-dec10/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)

A tiny program that writes the Moon's one-line review of Earth — after four
billion years of pulling its tides — to `/output/entry.txt`.

The line (119 characters):

> I still pull your tides, four billion years on; you came, left footprints
> in my dust, never called. Earth: three stars.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` validates the entry before writing: it must be non-blank, a single
line, and at most 140 characters.

## License

MIT — see [LICENSE](LICENSE).
