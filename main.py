"""BTC Tomorrow: The Sharpest One-Line Call.

Writes the winning call to /output/entry.txt.
Deterministic: the text is fixed, no input, no network.
The call is 136 characters, inside the gate of 1 to 160.
One sentence: the exact close, the midnight deadline, and the hedge.
"""

import os

TEXT = (
    "Bitcoin closes Friday at $51,900 as the midnight government-funding "
    "deadline passes without a deal and investors hedge into hard assets."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
