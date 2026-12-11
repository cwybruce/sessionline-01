#!/usr/bin/env python3
"""Write the expired-session notice to /output/entry.txt.

The notice is composed from named parts so each clause of the
one-line entry can be reviewed on its own, then guarded before
writing: it must stay a single line of at most 199 characters.
"""

from pathlib import Path

# Named parts of the single line, in reading order.
REASON = "Log in again for your security: your session expired, "
SAVED = "we saved your username, "
DELETED = "and deleted the finished essay."

MAX_LINE_LENGTH = 199


def compose_line() -> str:
    """Join the named parts and enforce the one-line contract."""
    line = REASON + SAVED + DELETED
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line == line.strip(), "entry must not have surrounding whitespace"
    assert len(line) <= MAX_LINE_LENGTH, (
        f"entry is {len(line)} chars, over the {MAX_LINE_LENGTH}-char limit"
    )
    return line


LINE = compose_line()


def main() -> None:
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
