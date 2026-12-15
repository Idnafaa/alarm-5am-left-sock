#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off.

An alarm clock that takes its job seriously has already done the
rounds before it texts its owner: the coffee maker has been told,
the cold floor has been told, and one sock has made other plans.
The line is assembled from its beats so the escalation — appliance,
floor, fugitive sock — stays easy to read and easy to tweak.
"""

import os
from pathlib import Path


def build_message() -> str:
    """Assemble the alarm clock's 5 a.m. text, beat by beat."""
    opener = "Wake up:"
    first_witness = "I informed the coffee maker,"
    second_witness = "the cold floor,"
    third_witness = "and your left sock;"
    punch = "only the sock is still hiding."
    beats = [opener, first_witness, second_witness, third_witness, punch]
    return " ".join(beats)


def output_directory() -> Path:
    """Resolve where entry.txt belongs, in the harness's order."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(variable)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    text = build_message()
    # Gate: UTF-8 text of 1 to 140 characters, ending with a period.
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
