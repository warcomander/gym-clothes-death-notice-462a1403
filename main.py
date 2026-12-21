"""Funniest One-Line Excuse for Hitting Snooze.

One sentence to the alarm, asking for five more minutes: the gym clothes
laid out by the door last night are still waiting for the man who laid
them out, and somebody has to break the news that he did not survive
the night. The five minutes are the time it takes to deliver that
death notice before the day can start.
"""

import os

ENTRY = (
    "Give me five minutes to tell the gym clothes by my door that "
    "the man who laid them out didn't survive the night."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
