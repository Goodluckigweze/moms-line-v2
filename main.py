"""Real Food or Biscuit Again?

Design notes: one exact line from a recurring Sunday call. The counted
detail is waking at 5 a.m. all week praying, the named detail is
Goodluck, and the bare image is biscuit standing in for real food.
The closing twist, hunger disgracing her prayers, is the humour of a
real mom turning care into a loving warning.
"""

import os

LINE = 'Every Sunday: "Goodluck, real food or biscuit again? Eat o. I woke at 5 a.m. all week praying; hunger will not disgrace my prayers."'


def main() -> None:
    assert LINE.isascii() and 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
