"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction to /output/entry.txt.
The call: agent payments arrive as plumbing (native Lightning/L402
support in named frameworks), not as robot buyers bidding up Bitcoin,
and stablecoins still carry most of what agents actually spend.
"""

import os

LINE = (
    "Bitcoin-AI in 2027: plumbing, not robot buyers — 60% chance at "
    "least two of LangChain, CrewAI, AutoGen ship native Lightning/L402 "
    "payments by Dec 31, while stablecoins carry most agent spending."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
