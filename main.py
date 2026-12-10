from pathlib import Path

LINE = (
    "Confession: half my confidence is formatting—add a heading and "
    "bullet points, and even my guesses start wearing a suit."
)


def main() -> None:
    """Write the one-sentence AI confession for grading."""
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
