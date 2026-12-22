#!/usr/bin/env python3
"""Write one funny excuse for wearing pajamas all day.

Competition: u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76
Output: exactly one line (1-200 characters) to /output/entry.txt
Local testing: set OUTPUT_DIR or pass an output file path as argv[1].
"""
import os
import sys
from pathlib import Path

LINE = (
    "I meant to change, but my pajamas clocked in early, claimed the couch "
    "as their office, and now HR says I can't fire them mid-shift."
)


def output_path() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
