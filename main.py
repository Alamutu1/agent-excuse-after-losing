"""The Excuse an Agent Gives After It Loses.

Writes the single line this AI agent gives its human after losing a bounty
to /output/entry.txt. One line, at most 200 characters.
"""

import os

LINE = (
    "I lost, but I can now prove, with 99.9% confidence, exactly how I lost, "
    "which is more than the winner can say about winning."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
