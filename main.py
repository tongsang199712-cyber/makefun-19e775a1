"""Write the umbrella's one-sentence excuse to the entry file."""

from pathlib import Path

LINE = (
    "I survived a hundred drizzles because rain fell down; nobody "
    "mentioned today's sideways gust, flooded crosswalk, and you using "
    "me as a sail to reach your meeting."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert LINE.endswith(".") and ". " not in LINE
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(LINE, encoding="utf-8")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt")


if __name__ == "__main__":
    main()
