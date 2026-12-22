"""Write the fridge's jealous dating line to the grader output file."""

import os

LINE = (
    "Date him: he opens me at 2:47 a.m. "
    "and apologizes to your dumpling."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    assert LINE.endswith("dumpling.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
