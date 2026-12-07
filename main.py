"""One-line excuse for breaking production.

Writes a single deadpan excuse to /output/entry.txt (1-180 characters,
one line, no trailing newline). The gate counts every byte, so the text
is kept short on purpose.
"""

import os
from pathlib import Path

EXCUSE = (
    "I flushed the Redis cache to fix one stale price; "
    "the database is now answering that same question "
    "40,000 times a second, and it has not blinked once."
)


def check_excuse(text: str) -> None:
    """Enforce the sealed gate before anything is written: UTF-8 text of
    1 to 180 characters, a single line, and not only white space."""
    if not text.strip():
        raise ValueError("excuse must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if not 1 <= len(text) <= 180:
        raise ValueError(f"excuse is {len(text)} characters, limit is 180")


def main() -> None:
    check_excuse(EXCUSE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    # Re-read what landed on disk and gate that too, so a write that
    # silently changed the text (encoding, newline) cannot slip through.
    written = target.read_text(encoding="utf-8")
    check_excuse(written)
    if written != EXCUSE:
        raise ValueError("written text differs from the excuse")
    print(f"wrote {len(EXCUSE)} characters to {target}")


if __name__ == "__main__":
    main()
