"""One original line about daily life with an AI assistant."""

from pathlib import Path

LINE = (
    "I outsourced my memory to an AI assistant, and now I confidently tell "
    "people 'as I mentioned earlier' about things only the chatbot heard."
)
MAX_CHARS = 140


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
