"""Emit the hashprice-rose call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "miners earn $22 a day per petahash, down 42% in a year; "
    "AI pay rose."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Miner pay down, AI pay rose.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
