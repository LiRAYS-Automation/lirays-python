"""Writes a number to a variable."""

import os
import sys

import lirays


def main() -> None:
    """Write what the command line says."""
    _, variable, number = sys.argv
    with lirays.connect(
        os.environ["LIRAYS_ADDRESS"],
        token=os.environ["LIRAYS_TOKEN"],
        key=os.environ.get("LIRAYS_KEY"),
    ) as plant:
        try:
            stored = plant.write(variable, float(number))
        except lirays.WriteUnknownError:
            print("look at the machine: it may be done or not")
        else:
            print(f"stored in the batch {stored.seq}")


if __name__ == "__main__":
    main()
