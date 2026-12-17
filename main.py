"""Write one excuse for being late to work.

Draft thinking: skip traffic and alarms entirely. The funniest
believable lateness is a small domestic standoff the teller was
too proud to walk away from -- a toddler, a missing shoe, and a
fridge nobody thought to check first.
"""

import os

# Revised: cut the neighbour and the surrender; the pride punchline
# ("letting a two-year-old win") lands faster and anyone can say it.
LINE = (
    "A toddler hid my left shoe in the fridge, and I refused "
    "to start my day by letting a two-year-old win."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
