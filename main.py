"""The broken umbrella pleads its case in a single sentence."""

import os

LINE = (
    "In my defense, you trained me on polite drizzle for years, then pointed "
    "me into a sideways gust over a puddle before your meeting and acted "
    "shocked when I filed for early retirement."
)


def write_entry():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    write_entry()
