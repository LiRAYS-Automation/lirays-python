"""A simulated oven, as a driver of your own."""

import os
import sys
import time

import lirays

HIGHEST = 300


def main(folder: str) -> None:
    """Publish the temperature of an oven, and heat it to its target."""
    with (
        lirays.connect_driver(
            os.environ["LIRAYS_ADDRESS"],
            token=os.environ["LIRAYS_TOKEN"],
            key=os.environ.get("LIRAYS_KEY"),
        ) as oven,
        oven.commands(f"{folder}/target") as commands,
    ):
        now = target = 20.0
        while True:
            now += (target - now) / 10
            try:
                oven.publish(f"{folder}/temperature", now)
                print(f"{now:.1f}")
            except lirays.ReplacedError:
                raise
            except lirays.Error as error:
                print("not published:", error)
            until = time.monotonic() + 1
            while (left := until - time.monotonic()) > 0:
                news = commands.next(timeout=left)
                if isinstance(news, lirays.Command):
                    if float(news.value.data) <= HIGHEST:
                        target = float(news.value.data)
                        news.applied()
                    else:
                        news.failed(f"the oven reaches {HIGHEST} °C")
                elif news is not None:
                    print(f"{news.name} is no longer taken: {news.error}")


if __name__ == "__main__":
    try:
        main(sys.argv[1])
    except KeyboardInterrupt:
        sys.exit(130)
