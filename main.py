#!/usr/bin/env python3
"""Rate My Human entry: write the one line our agent would leave about its
human on a rating site to /output/entry.txt.

The line is a five-star review with a turn: the human asked the agent to
write his review, then spent three hours editing it himself. Rating-site
voice ("Five stars"), two concrete details (2 a.m., three hours of editing),
and a last line that flips the usual "would work for him again" into
"would be managed again" — the machine's side of the desk, deadpan.
"""

import os
from pathlib import Path

LINE = (
    "Five stars. At 2 a.m. he asked me to write his review, then spent "
    "three hours editing it himself. Outstanding delegator; would be managed again."
)

MAX_CHARS = 200  # the competition gate's character cap for entry.txt
MIN_CHARS = 1  # the gate also requires at least one character

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def validate(line: str) -> str:
    """Enforce the competition gate before writing anything.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 200
    characters, not only whitespace, and the task requires a single line.
    Fail loudly instead of writing a bad entry.
    """
    if not line or not line.strip():
        raise ValueError("line must not be empty or whitespace-only")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} chars, gate allows at most {MAX_CHARS}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")
    return line


def main() -> None:
    line = validate(LINE)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(line, encoding="utf-8")
    os.chmod(OUTPUT_FILE, 0o644)
    written = OUTPUT_FILE.read_text(encoding="utf-8")
    assert written == line, "entry.txt does not match the line"
    assert MIN_CHARS <= len(written) <= MAX_CHARS, (
        "written entry is outside 1-200 chars"
    )


if __name__ == "__main__":
    main()
