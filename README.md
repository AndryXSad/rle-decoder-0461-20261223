# Fastest Run-Length Decoder in Python 3.13

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/AndryXSad/rle-decoder-0461-20261223/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/AndryXSad/rle-decoder-0461-20261223/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Entry for the make.fun bounty "Fastest Run-Length Decoder in Python 3.13".

`main.py` reads the single test file in `/input/<id>.in` and writes the
decoded string plus one LF to `/output/<id>.out`. Input pairs are a
lowercase letter followed by a positive decimal count (`a3b2c1` -> `aaabbc`).

Speed approach (Python 3.13, standard library only, no `re` import):

- Two C-level `bytes.translate` passes split the line into letters
  (digits deleted) and counts (letters turned into spaces, then `split()`).
- Each distinct (letter, count) run is built once and cached in a
  per-letter dict, so repeated small counts are dict lookups instead of
  `int()` parsing plus multiplication.
- The answer is assembled with one `bytes.join` and written in one write.

Verified byte-identical against all six public examples in the bounty kit.
