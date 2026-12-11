#!/usr/bin/env python3
"""Write one funny excuse for being late to entry.txt.

The joke avoids the usual traffic/alarm/cat culprits: a supposedly
one-second sit-down escalates into a custody dispute with the chair.
"""

import os
import tempfile
from pathlib import Path

LINE = "Sorry I'm late — I sat down for just one second, and the chair immediately filed for custody."


def validate(line: str) -> None:
    """Enforce the gate: one non-blank UTF-8 line, 1-200 characters."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    line.encode("utf-8")


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    # Atomic publish: write a temp file in the same directory, then rename.
    fd, tmp_name = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as tmp:
            tmp.write(LINE)
        os.replace(tmp_name, output_dir / "entry.txt")
        os.chmod(output_dir / "entry.txt", 0o644)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except FileNotFoundError:
            pass
        raise


if __name__ == "__main__":
    main()
