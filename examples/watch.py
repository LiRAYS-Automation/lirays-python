"""Shows what some variables have, each time they change."""

import os
import sys

import lirays


def main() -> None:
    """Follow the variables of the command line until Ctrl+C."""
    with lirays.connect(
        os.environ["LIRAYS_ADDRESS"],
        token=os.environ["LIRAYS_TOKEN"],
        key=os.environ.get("LIRAYS_KEY"),
    ) as plant:
        for news in plant.follow(sys.argv[1:]):
            if isinstance(news, lirays.Lost):
                print(f"{news.name} is no longer followed: {news.error}")
                continue
            note = "" if news.is_current else " (no connection)"
            if news.value is None:
                print(f"{news.name}: no value yet{note}")
            else:
                quality = news.value.quality.value
                print(f"{news.name}: {news.value.data} {quality}{note}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(130)
