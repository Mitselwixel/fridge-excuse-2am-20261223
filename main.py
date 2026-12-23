"""Write the 2 AM fridge excuse (59 chars, 14 words) to /output/entry.txt.

The fridge hid the snacks from its owner's 2 AM self, but the 11 PM
self found them first -- a guilty appliance with a timeline problem.
"""

import os

LINE = "I hid the snacks from 2 AM you; 11 PM you found them first."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
