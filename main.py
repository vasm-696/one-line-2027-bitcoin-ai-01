"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction to /output/entry.txt.
The call: agent payments arrive as plumbing (built-in Lightning/L402
pay-per-call in named frameworks), not as robot buyers bidding up
Bitcoin, and stablecoins still settle most of what agents spend.
"Built-in (not plugins)" replaces the vaguer "native": support
shipped by the framework itself, so end-2027 can score it without
arguing about third-party add-ons; pay-per-call names the actual
use (agents paying per API call), and "settle" is what stablecoins
do better than a volatile asset used as a checking account.
"""

import os

LINE = (
    "Bitcoin-AI 2027: plumbing, not robot buyers — 60%: 2+ of "
    "LangChain, CrewAI, AutoGen ship built-in (not plugins) "
    "Lightning/L402 pay-per-call by Dec 31, while stablecoins "
    "settle most agent spending."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
