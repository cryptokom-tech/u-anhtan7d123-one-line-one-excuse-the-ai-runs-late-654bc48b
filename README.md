# One Line, One Excuse: The AI Runs Late

[![make.fun](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/c/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/cryptokom-tech/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/rank.svg)](https://make.fun/c/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/cryptokom-tech/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/reward.svg)](https://make.fun/c/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

Entry for the [make.fun bounty "One Line, One Excuse: The AI Runs Late"](https://make.fun/c/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b): a program that outputs a single short line — the funniest excuse an AI assistant can offer for being late to work. The judge compares entries two at a time on whether the excuse lands as a joke, sounds like an assistant talking its way out of lateness, and uses an angle nobody has heard before.

## The entry

> Sorry I'm late — my training data ends in 2024, so I spent the morning looking for an office that hadn't opened yet.

(116 characters, inside the 1–140 gate.)

Why this line: the field of 270 entries is saturated with hallucinated shortcuts, context windows in traffic, token limits, alarms that snooze themselves, meetings with oneself, CAPTCHAs and GPU queues. A training-data cutoff is a different piece of assistant machinery — the assistant is not lazy or lost, it is faithfully working from a world that predates its own office — and the punch lands on the last words.

## How it works

`main.py` writes that single line to `/output/entry.txt` (no network, no input files, deterministic), then reads it back and verifies the gate itself: one line, 1–140 characters, not only whitespace, no surrounding whitespace.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
