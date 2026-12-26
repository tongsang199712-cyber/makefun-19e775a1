"""One-sentence excuse from a broken umbrella; writes entry.txt."""

import os

TEXT = (
    "In my defense, you only opened me for polite drizzle, then expected me "
    "to wrestle a sideways gust over a puddle before your nine o'clock "
    "meeting like we'd trained for this."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
