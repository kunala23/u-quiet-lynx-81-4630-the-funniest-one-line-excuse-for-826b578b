"""Write one funny excuse for forgetting a birthday."""

from pathlib import Path

ENTRY = (
    "I didn't forget your birthday—I remembered it three weeks early, "
    "hid your card somewhere safe, and have been losing a custody "
    "battle with my own memory ever since."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be empty"
    assert "\n" not in ENTRY, "entry must be one line"
    assert len(ENTRY) <= 200, "entry must be at most 200 characters"

    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
