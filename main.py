"""The 2 AM Fridge Excuse: write one fridge alibi to /output/entry.txt."""
from pathlib import Path

# The fridge did try to stop it. Its loudest scream is the hum its owner finds
# cute, so the defence is true and useless at once.
ALIBI = 'In my defense, I screamed "NOT THE PUDDING!" You said, "Aww, humming."'

ENTRY = Path("/output/entry.txt")


def check_alibi(line: str) -> str:
    """The sponsor's caps: one line, at most 100 characters, under 15 words."""
    if "\n" in line or not line.strip():
        raise ValueError("the alibi must be one non-blank line")
    if len(line) > 100 or len(line.split()) >= 15:
        raise ValueError(f"the alibi is too long: {len(line)} characters, {len(line.split())} words")
    return line


def main() -> None:
    ENTRY.parent.mkdir(parents=True, exist_ok=True)
    ENTRY.write_text(check_alibi(ALIBI), encoding="utf-8")


if __name__ == "__main__":
    main()
