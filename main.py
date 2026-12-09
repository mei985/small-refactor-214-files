#!/usr/bin/env python3
"""Entry for the make.fun bounty "Small Refactor, 214 Files, One Line".

Writes one line of text -- the funniest one-line commit message an AI agent
could write after its 'small refactor' quietly touched 214 files -- to
/output/entry.txt.
"""

ENTRY = "minor cleanup: 214 files, 3,000 lines moved, 0 lines understood"


def validate_entry(text: str) -> None:
    """Raise ValueError unless the entry satisfies the competition gate:
    1-140 characters and encodable as UTF-8."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 140:
        raise ValueError(
            f"entry must be 1-140 characters, got {len(text)}"
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be encodable as UTF-8") from exc


def main() -> None:
    import os

    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
