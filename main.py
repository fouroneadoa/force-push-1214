#!/usr/bin/env python3
"""Friday Force-Push Excuses: write one excuse line to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Sorry, I force-pushed main at 4:58 Friday to fix a typo in "
    "CODEOWNERS: your name. Now 23 approvals route to my token, "
    "including this apology \u2014 approved."
)

MAX_CHARS = 200


def check_length(text: str) -> str:
    """Gate mirror: UTF-8 text of 1 to 200 characters, not only space."""
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    text.encode("utf-8")
    return text


def check_one_line(text: str) -> str:
    """One tight line naming the force-push, main and Friday."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    lowered = text.lower()
    for needle in ("force-pushed", "main", "friday"):
        if needle not in lowered:
            raise ValueError(f"entry is missing {needle!r}")
    return text


def output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    return Path(chosen) if chosen else Path("/output")


def main() -> None:
    entry = check_one_line(check_length(ENTRY))
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
