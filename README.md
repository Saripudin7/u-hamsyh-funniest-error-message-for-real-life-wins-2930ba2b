# Funniest Error Message for Real Life Wins

[![make.fun · u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/Saripudin7/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/Saripudin7/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)

An entry for the [make.fun competition](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b):
one original, painfully relatable single-sentence error message about
an everyday human problem, complete with a realistic error code.

## The error message

> ERR_SNOOZE_OVERFLOW: You pressed snooze 14 times, so your alarm has quietly resigned and left a farewell note on the nightstand.

Everyone who has ever fought their alarm recognises the problem in the
first few words, the deadpan code feeds the joke instead of interrupting
it, and the funniest words — the resignation and the farewell note — sit
at the very end, where they earn the read.

## How it works

`main.py` writes the fixed message to `entry.txt` in the output directory
(`$MAKEFUN_OUTPUT_DIR` when set, otherwise `/output`). Before writing, it
validates the message against the competition rules:

- 1 to 180 characters (the gate in `RULES.txt`)
- exactly one sentence, plain text, no newline or control characters
- at most 25 words
- not only whitespace, no leading or trailing whitespace

The output is deterministic: the message is a constant, so repeated runs
produce byte-identical `entry.txt` files.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
