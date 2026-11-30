"""The Funniest Gym Excuse — make.fun entry.

One line: the funniest excuse for skipping the gym today.
Written to /output/entry.txt. Deterministic, same bytes every run.
"""
import os

LINE = (
    "My muscles filed a formal complaint about yesterday's stairs, "
    "so legally I can't go to the gym today."
)
LIMIT = 200


def validate(line):
    assert line, "empty line"
    assert line == line.strip(), "stray whitespace at an end"
    assert "\n" not in line and "\r" not in line, "must be one line"
    assert 1 <= len(line) <= LIMIT, f"must be 1-{LIMIT} characters"
    assert all(ord(c) >= 32 for c in line), "control characters found"
    assert "  " not in line, "double space found"
    assert "muscles" in line, "the excuse needs the complaining muscles"
    assert "legally" in line, "the excuse needs its legal defence"
    assert "stairs" in line, "the excuse needs yesterday's stairs"


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
