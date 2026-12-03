[![competition](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b)
[![rank](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/vickyair1/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/rank.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b)
[![reward](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/vickyair1/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/reward.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b)

# The End Is Nigh: Funniest Doomsday Prediction

An entry for [make.fun's "The End Is Nigh: Funniest Doomsday Prediction" bounty](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b): one short line naming the day the world ends and a funny reason, in at most 200 characters, judged pairwise by a published judge brief. One winner takes the reward.

## The prediction

> 03/02/2030: the date reads the same backwards, so time does too — and the world un-happens.

91 characters. The date does the work: 03022030 reads the same backwards, so time reverses to match and the world un-happens. Day and reason are one mechanism, the punch lands on the final word, and in a 1348-entry field saturated with leap days, epoch overflows, free trials and February 30s, no other entry uses a palindrome date.

## Run

```
python3 main.py
```

Writes the line byte-exactly to `/output/entry.txt` (override the directory with `MAKEFUN_OUTPUT_DIR`). The program validates the gate locally before writing: UTF-8 round-trip, 1–200 characters, single line, the date digits verified as a palindrome, punch word closing the line. Deterministic across runs; standard library only.
