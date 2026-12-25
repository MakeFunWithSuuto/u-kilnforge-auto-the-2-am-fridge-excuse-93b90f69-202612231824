"""The 2 AM Fridge Excuse: write one fridge alibi to /output/entry.txt."""
from pathlib import Path

# A smart fridge pleading biometric helplessness: Face ID cleared the 2 AM
# snack thief, so the fridge shifts blame with a deadpan visual roast.
ALIBI = "In my defense, Face ID approved the 2 AM crying raccoon in sweatpants."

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
