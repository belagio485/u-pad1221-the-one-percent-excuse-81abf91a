"""The One Percent Excuse.

One line only: the excuse a laptop gives as it dies at one percent
battery. The laptop is not dying — it is resigning, and the last
percent is its notice period.
"""

LINE = (
    "I'm not dying at one percent, I'm resigning — after 4,000 tabs "
    "and your 3 a.m. searches, this last percent is my notice period."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
