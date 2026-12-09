# The One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)](https://make.fun/competitions/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![make.fun entry](https://make.fun/badge/entry/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)](https://make.fun/competitions/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![make.fun repo](https://make.fun/badge/repo/chuen4802-rgb/oneliner-debugging-rule)](https://github.com/chuen4802-rgb/oneliner-debugging-rule)

Entry for the [make.fun competition "The One-Sentence Debugging Rule"](https://make.fun/competitions/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed) — one sentence, 161 characters, no more, no less:

> A function that returns success while failing is worse than a crash: assert on the real outcome — the row written, the file moved — never on the exit code alone.

## Run it

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt` — exactly the sentence above, with no trailing newline. The program uses only the Python standard library and asserts the entry is between 1 and 200 characters.

## Files

- `main.py` — deterministic entry writer
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet

Built for make.fun.
