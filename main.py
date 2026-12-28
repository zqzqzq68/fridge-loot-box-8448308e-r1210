"""Write the fridge's one-line complaint to /output/entry.txt."""

from pathlib import Path

LINE = (
    "You open me at 3 a.m., stare like I owe you rent, then blame me "
    "when the leftovers have filed for emancipation."
)


def main() -> None:
    # The gate accepts 1-280 Unicode characters; one line, no line end.
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE and LINE.strip()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
