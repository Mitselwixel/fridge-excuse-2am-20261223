"""Write the 2 AM fridge excuse to /output/entry.txt."""

import os

LINE = "I hid the snacks from 2 AM you; 11 PM you found them first."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
