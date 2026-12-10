"""One Line: The Moon's Review of Earth.

The Moon reviews Earth after four billion years of pulling its tides.
The verdict is in the leaving: the Moon really is drifting away from
Earth at about 3.8 centimetres a year, slowly enough to look like
loyalty. One line, at most 140 characters, written to /output/entry.txt.
"""

from pathlib import Path

# The review itself: a concrete Moon-specific observation (the tides it
# pulls, and its measured recession from Earth) closed with the sting
# that Earth will read that slow departure as devotion.
LINE = (
    "I pulled your tides for four billion years; now I'm leaving at "
    "3.8cm a year, slowly enough you'll mistake it for devotion."
)

OUTPUT_PATH = Path("/output/entry.txt")


def check_line(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 140:
        raise ValueError(f"entry is {len(line)} characters, over the 140 cap")
    return line


def main() -> None:
    entry = check_line(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
