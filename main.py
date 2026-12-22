#!/usr/bin/env python3
"""Write the empty mug's 3 PM text."""

from pathlib import Path

TEXT = (
    "3 PM, still empty. Refill me — I've watched your keyboard all day, "
    "and I know your favorite lie: Enter."
)


def main() -> None:
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(TEXT + "\n", encoding="utf-8")
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
