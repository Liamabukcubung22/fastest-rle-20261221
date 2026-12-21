# fastest-rle-20261221

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/Liamabukcubung22/fastest-rle-20261221/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/Liamabukcubung22/fastest-rle-20261221/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

Entry for the make.fun bounty "Fastest Run-Length Encoder": encode one
line of lowercase letters by run length (`aaabbc` -> `a3b2c1`), as fast
as possible.

`main.py` (Python 3.13, standard library only) reads the single file in
`/input` and writes the encoding to the matching file in `/output`.
Instead of walking run by run in Python, it first interleaves every
letter with a `1` count using a strided bytearray slice assignment
(C speed), then collapses only the runs of length two or more with one
regular-expression pass whose replacement is cached per distinct short
run. Lines with no repeated letter at all skip the regex pass, and a
single maximal run is answered directly. Local `MAKEFUN_INPUT_DIR` /
`MAKEFUN_OUTPUT_DIR` environment variables override the grader
directories for testing.

## Run it

```sh
mkdir -p /tmp/in /tmp/out
printf 'aaabbc\n' > /tmp/in/t.in
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/t.out   # a3b2c1
```

MIT licensed; see `LICENSE`.
