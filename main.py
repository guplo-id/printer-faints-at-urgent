"""The Printer Excuse Open: one excuse line for the printer that dies
exactly when the document matters."""

import os

LINE = (
    "It printed forty lunch menus without a hiccup, "
    "then read the word URGENT and fainted."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
