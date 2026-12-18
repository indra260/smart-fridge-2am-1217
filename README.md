# Smart Fridge at 2 AM — I Live Here

[![make.fun](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![Rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/indra260/smart-fridge-2am-1217/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![Reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/indra260/smart-fridge-2am-1217/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

Entry for the make.fun bounty "What Your Smart Fridge Judges You
For at 2 AM": one group-chat sentence from the fridge, written
deterministically to `/output/entry.txt`.

The line: on the fourth 2 AM opening, he is checking again whether
the cheesecake regenerated. It did not. The fridge checked. The
fridge lives here.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Standard library only, no network, no randomness. The program
checks its own output against the 1–180 character gate and for
the 2 AM / fourth-opening premise before writing.
