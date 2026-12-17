# The 84-Inch Couch vs. the 31-Inch Doorway — Size Is a Mindset

[![make.fun · u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b) [![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/zaww-rz/makefun-bug-lines-dec17/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b) [![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/zaww-rz/makefun-bug-lines-dec17/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

One self-incriminating bug-report subject line for
[Self-Incriminating Bug Lines: The Long Comedy Jam](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b):
the reporter measured the doorway, dismissed the warning as "negativity," and
clicked Buy anyway — the twist lands on the last word.

> Checkout charged me $1,899 for an 84-inch couch after I measured my 31-inch doorway, called the warning 'negativity,' and clicked Buy to prove size is a mindset.

161 characters, one line, well inside the 200-character gate.

## Run

```bash
python3 -P -s main.py   # writes /output/entry.txt (falls back to output/)
```

## Test

```bash
python -m pytest -q     # asserts one line, 1–200 characters, trailing newline
```

CI (`.github/workflows/verify.yml`) runs the same test plus the entrypoint and
asserts the output is a single line of at most 200 characters.

## License

MIT — see [LICENSE](LICENSE).
