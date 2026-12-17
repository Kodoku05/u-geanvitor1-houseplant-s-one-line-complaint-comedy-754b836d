"""Write the houseplant's one-line complaint to /output/entry.txt.

The line was picked from the scored candidates in CANDIDATES.md: the neglect
is stated up front, the laugh is a status reversal (the cactus, of all
plants, has sent a bereavement casserole), and the closing tag re-lands the
joke instead of explaining it. 99 characters, inside the 1-160 gate.
"""

import os

# Deterministic output: the same 99-character line on every run.

LINE = (
    "Seven days without water, and the cactus just sent a casserole. "
    "The cactus. He drinks twice a year."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
