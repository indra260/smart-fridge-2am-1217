# Smart Fridge at 2 AM — I Am the Food at Home

[![make.fun](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![Rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/indra260/smart-fridge-2am-1217/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![Reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/indra260/smart-fridge-2am-1217/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

Entry for the make.fun bounty "What Your Smart Fridge Judges You
For at 2 AM": one group-chat sentence from the fridge, written
deterministically to `/output/entry.txt`.

The line (118 characters): at 2:07 AM, on the fourth opening,
after 47 seconds of staring, he tells a full fridge there is
nothing to eat. The fridge replies that it is the food at home.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Standard library only, no network, no randomness. The program
checks its own output against the 1–180 character gate and for
the timestamp, fourth-opening, and 47-second details before
writing. `ENTRY_OUT` may override the output path for testing.
