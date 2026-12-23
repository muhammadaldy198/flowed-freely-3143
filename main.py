"""Emit the flowed-freely call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "Hourglass would let old Bitcoin out 1 per block; "
    "AI flowed freely."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Coins throttled, flowed freely.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
