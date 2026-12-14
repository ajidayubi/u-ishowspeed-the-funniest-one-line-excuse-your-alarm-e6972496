"""Write the alarm clock's own excuse for not waking its owner.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
one English line in the alarm clock's voice.
"""

from pathlib import Path

# Revised: add the laundry-basket flight so the excuse sounds lived-in.
LINE = (
    "I didn't ring because after nine snoozes, two threats, and one "
    "flight into the laundry basket, I figured we'd mutually resigned "
    "from mornings."
)
MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise ValueError(f"line breaks the {MAX_CHARS}-character gate")
    if "\n" in LINE:
        raise ValueError("entry must be a single line")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
