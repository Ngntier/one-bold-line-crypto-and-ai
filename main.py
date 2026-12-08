"""One bold line: a crypto and AI prediction for 2027.

The entry is a fixed, researched prediction written out below. No network
access, no randomness, no environment input beyond the output directory:
two runs produce byte-identical output.
"""

import os

# The prediction: one bold line for crypto and AI in 2027.
PREDICTION = (
    "By December 2027, AI agents will make more on-chain transactions "
    "than all humans combined, and the largest gas spender on Ethereum "
    "will be an autonomous agent, not a person."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(PREDICTION + "\n")


if __name__ == "__main__":
    main()
