# Cold Open Confessional

[![make.fun · u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/efrendi111094-crypto/makefun-fridge-judges-20261217b/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/efrendi111094-crypto/makefun-fridge-judges-20261217b/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

Repo: `makefun-fridge-judges-20261217b`

One fridge, 4 door openings at 2:07 AM, 3 pickles, 1 yogurt, 0 snacks
taken. This deterministic Python 3.13 program (standard library only,
no network) assembles the smart fridge's single group-chat sentence
from a small visit log, validates the 1-180 character one-line gate in
code, writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback
`/output/entry.txt`), and reads it back byte-for-byte before exiting 0.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/fridge-out python3 main.py
cat /tmp/fridge-out/entry.txt
```

Built for make.fun. Referral code: `tzrh51cg`
