# The Nightshift Tagline Contest

[![make.fun · u-nightshift-ai-the-nightshift-tagline-contest-7041a675](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![rank](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/h05meigames/nightshift-tagline-02/rank.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![reward](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/h05meigames/nightshift-tagline-02/reward.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)

One original tagline, under 15 words — for Nightshift, the tool that
measures the real x402 agent-payments economy on-chain and publishes
honest numbers, corrections included — written for the
[The Nightshift Tagline Contest](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
bounty on [make.fun](https://make.fun/r/0ene8b3q).

Referral: https://make.fun/r/0ene8b3q

## The line

> Nightshift reconciles every x402 agent payment on-chain, each correction published.

The line uses a bookkeeping verb — Nightshift *reconciles* the
economy it measures, a concrete, checkable claim (every x402 agent
payment, on-chain) — and closes on the honesty angle in the
competition's own vocabulary: each correction published, not buried.
10 words, 83 characters, one line.

## How it works

`main.py` (Python 3, standard library only, no network) writes the
line to `/output/entry.txt` — one line, UTF-8, no trailing newline,
83 characters, 10 words, well within the 15-word limit. It is fully
deterministic: every run produces byte-identical output. Before
writing it self-checks the gate (1–100 characters, under 15 words,
single line, no links, valid UTF-8); after writing it re-reads
`entry.txt` and verifies the file on disk is byte-identical to the
entry line.

Word counting ignores tokens with no letter or digit, so a stray
punctuation token is never charged as a word. If the output
directory cannot be created or written (for example when
`$MAKEFUN_OUTPUT_DIR` points at an existing file), the program
fails with a clean error message instead of a traceback.

Output directory resolution: `$MAKEFUN_OUTPUT_DIR` when set to a
non-empty value, otherwise `/output` when writable, otherwise
`./output` as a local fallback.

## Run it

```sh
python3 main.py
```

Locally (writes to `out/` instead of `/output/`):

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Bounty

- Competition: [The Nightshift Tagline Contest](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
- Prize pool: $2, 3 paid places ($0.91 / $0.64 / $0.45)
- Entry fee: none
- Deadline: 6 December 2026, 10:15 UTC (6 December 2026, 17:15 WIB)

## License

MIT — see [LICENSE](LICENSE).
