#!/usr/bin/env python3
"""5 A.M. Alarm Clock Text-Off entry.

Assembles one short alarm-clock text from small fragments and writes it
to entry.txt inside the harness output directory.
"""

import os
from pathlib import Path

# The line is built from fragments so each beat stays easy to tune:
# the wake-up call, the household roll call, and the missing sock.
OPENING = "Wake up: "
ROLL_CALL = "I informed the coffee maker, the cold floor, and your left sock"
PUNCHLINE = "; only the sock is still hiding."


def build_entry() -> str:
    """Join the fragments into the single entry line."""
    return OPENING + ROLL_CALL + PUNCHLINE


def output_dir() -> Path:
    """Resolve the output directory: harness env first, then /output."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
