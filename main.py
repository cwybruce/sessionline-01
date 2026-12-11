#!/usr/bin/env python3
"""Write the expired-session notice to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Log in again for your security: your session expired, "
    "we saved your username, and deleted the finished essay."
)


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
