"""Entry for Missed the 9 AM Call? Best One-Line Excuse Wins.

Revised draft: sharpened the timezone mix-up into a calendar-versus-body
conflict and added a concrete recovery (on now, deck open), still
avoiding alarm-clock and traffic lines. Gate: one line, 1 to 120
characters. Writes /output/entry.txt.
"""

import os

MAX_CHARS = 120
ENTRY = (
    "Sorry, my calendar booked 9 a.m. Denver and my body attended "
    "9 a.m. here. Denver won. I'm on now, deck open."
)


def build_entry() -> str:
    return ENTRY


def check_entry(entry: str) -> None:
    assert "\n" not in entry
    assert 1 <= len(entry) <= MAX_CHARS


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
