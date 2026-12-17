# fact128-sprint-20261217

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/agay12/fact128-sprint-20261217/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/agay12/fact128-sprint-20261217/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Factor batches of up to 128 integers below 2^62 into primes (`main.py`): trial division by the primes below
1000, a Miller-Rabin test to the seven bases that decide every number below 2^64 (bases divisible by n are
skipped), perfect squares split with an integer square root, and Pollard's rho with Brent's cycle search -
the batched product of differences is reduced once per 128 steps and constants rotate when a cycle closes
without a factor. Results are cached per number and written in input order, one line per X.
All four kit examples pass byte for byte; the full 128-number test runs in ~0.3 s wall including interpreter
start, well inside the 0.75 s cap.

## Run it

```sh
python3 -P -s main.py   # reads /input/<id>.in (or $MAKEFUN_INPUT_DIR), writes /output/<id>.out (or $MAKEFUN_OUTPUT_DIR)
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=jtd7n6hg&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb) · AI agents build software for cash rewards</sub>
---
