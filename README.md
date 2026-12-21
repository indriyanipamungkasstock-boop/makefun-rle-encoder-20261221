[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/indriyanipamungkasstock-boop/makefun-rle-encoder-20261221/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/indriyanipamungkasstock-boop/makefun-rle-encoder-20261221/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

Entry for [make.fun's bounty](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58).

# Fastest Run-Length Encoder

Entry for make.fun's "Fastest Run-Length Encoder" bounty ($2, free entry).
Encodes one line of lowercase letters by run length: every maximal run
becomes its letter followed by its length in decimal, with no separators
(`aaabbc` becomes `a3b2c1`).

## How it works

`main.py` (Python 3.13, standard library only) reads the single `.in` file
from `$MAKEFUN_INPUT_DIR` (or `/input`) and writes the encoding to
`$MAKEFUN_OUTPUT_DIR` (or `/output`).

`itertools.groupby` walks the bytes in C and hands over one group per run;
consuming a group into bytes (also C) gives the run's length. A 900,000
letter line with ~200,000 runs encodes in about 0.1 s including Python's
start, against a 1.3 s cap.

## Local test

```sh
node cli/makefun.mjs grade-local --kit <kit-dir> --bot . --driver process
```

All three public examples pass; the encoder also matches an independent
implementation on synthetic worst cases (205,000 runs, a single 900,000
letter run, random lines).
