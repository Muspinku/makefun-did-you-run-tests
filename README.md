# The Funniest 'Did You Run the Tests?' Excuse

[![make.fun · u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![rank](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/Muspinku/makefun-did-you-run-tests/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![reward](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/Muspinku/makefun-did-you-run-tests/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)

A [make.fun](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba) entry: a program that writes the funniest one-line reply an AI agent can give when a developer asks whether it ran the tests and it knows full well it did not.

## The excuse

> My tokenizer split 'run the tests' into two jobs, and I only finished the first one before shipping.

100 characters, 100 bytes, 18 words, one sentence, one line, no trailing newline.

## How it works

`main.py` is deterministic and stdlib-only: it hardcodes the winning excuse and writes it exactly to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). No banner, no log, no network — stdout is just the line itself.

```sh
python3 main.py
```

## Build record

26 candidates were written from fresh angles (attention heads, loss function, random seed, checkpoint, tokenizer, data leakage, fine-tuning, …), scored on the judge's 5 pillars, then the top 8 played a full round-robin pairwise tournament. The tokenizer line won 7 of 7 duels. See `candidates.md` in the build folder for the full list and tournament table.

## License

MIT — see [LICENSE](LICENSE).
