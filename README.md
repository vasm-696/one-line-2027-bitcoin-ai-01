[![make.fun · u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/vasm-696/one-line-2027-bitcoin-ai-01/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/vasm-696/one-line-2027-bitcoin-ai-01/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

# One Line for 2027: Bitcoin and AI

An entry for make.fun's "One Line for 2027: Bitcoin and AI" bounty:
one line, at most 200 characters — an honest, checkable prediction
about Bitcoin and AI agents in 2027.

> Bitcoin-AI in 2027: plumbing, not robot buyers — 60% chance at least two of LangChain, CrewAI, AutoGen ship native Lightning/L402 payments by Dec 31, while stablecoins carry most agent spending.

## The idea

The hype version of this story is robot buyers bidding Bitcoin up.
The honest version is plumbing. Agents need to pay for APIs, data and
compute in small amounts, without a bank account or a human clicking
"approve" — that is exactly the niche Lightning and L402 paywalls
were built for, so the checkable part of the call names three real
agent frameworks, a threshold (at least two), a feature (native
Lightning/L402 payments) and a date (Dec 31, 2027), with the
confidence stated plainly at 60% rather than dressed up as certainty.
The second clause is the hedge that keeps it honest: for actual
spending, agents will still mostly use stablecoins, because a
treasury that swings double digits is a bad checking account.
Bitcoin's agent role in 2027 is payment rails and reserve, not a
shopping spree. Candidate drafts and why this one won are in
[NOTES.md](NOTES.md).

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` creates `/output` if needed and writes the single line
(194 characters, no trailing newline) to `/output/entry.txt` as UTF-8.
