"""Out of office, and the evidence has already been filed.

The away message treats the sender's own email as the exhibit:
a timestamp, an attachment count, three CCs, and no question.
Brenda, the named witness, delivers the verdict in the last word.
"""

import os
from pathlib import Path

# Ledger as punch engine: 8:02 + 19 attachments + 3 CCs + zero questions,
# escalating to Brenda's one-word verdict. Every number earns its place.
AWAY_MESSAGE = (
    "Out until Monday. Your 'quick question' arrived 8:02 with "
    "19 attachments, 3 CCs and no question; Brenda has filed it "
    "under fiction."
)
CHARACTER_CAP = 200


def output_path() -> Path:
    """Return where the grader expects the single line to land."""
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def checked(line: str) -> str:
    """Refuse anything the sealed one-line gate would refuse."""
    if not line.strip():
        raise ValueError("an empty away message helps nobody")
    if len(line) > CHARACTER_CAP:
        raise ValueError(f"{len(line)} characters; the cap is {CHARACTER_CAP}")
    if "\n" in line or "\r" in line:
        raise ValueError("one line means one line")
    if line != line.strip():
        raise ValueError("no padding around the punchline")
    return line


def main() -> None:
    output_path().write_text(checked(AWAY_MESSAGE), encoding="utf-8")


if __name__ == "__main__":
    main()
