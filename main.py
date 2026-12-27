"""Write a one-sentence New Year's Day out-of-office reply."""

import os

LINE = (
    "I'm out of office for New Year's Day, and my resolution to stop "
    "procrastinating starts tomorrow \u2014 conveniently, so do I."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
