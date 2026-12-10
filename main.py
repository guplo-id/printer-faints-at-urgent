"""The Printer Excuse Open: one excuse line for the printer that dies
exactly when the document matters."""

import os

LINE = (
    "It printed forty lunch menus without a hiccup, "
    "then read the word URGENT and fainted."
)


def validate(line: str) -> None:
    assert line.strip() and "\n" not in line, "one clean line"
    assert 1 <= len(line) <= 160, f"gate is 1..160 chars, got {len(line)}"
    assert "URGENT" in line and line.endswith("fainted."), "punchline last"


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
