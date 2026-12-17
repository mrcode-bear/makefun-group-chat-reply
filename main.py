"""The One Reply That Ends Any Group-Chat Argument: one message, max 25 words.

Revision: verified locally at 18 words; dish-duty threat kept deadpan.
"""

import os

LINE = (
    "Family meeting is adjourned: whoever types next is washing all the "
    "dishes at the next gathering, no appeals."
)

assert len(LINE.split()) <= 25, len(LINE.split())
assert "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
