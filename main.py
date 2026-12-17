"""Cron Job Confessions: one 140-character excuse, written deterministically."""

import os

# The apology itself has been repeating all day; this one is the monthly one.
LINE = (
    "Sorry, I set my cron to * * * * * for 'monthly,' so I've apologized "
    "1,439 times today. This is the regularly scheduled monthly apology."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
