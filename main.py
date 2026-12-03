#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction — entry program.

Writes one doomsday prediction line to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "03/02/2030: the date reads the same backwards, so time does too "
    "\u2014 and the world un-happens."
)


def validate(line: str) -> bytes:
    # Sealed gate: UTF-8 text of 1 to 200 characters, not only white space.
    data = line.encode("utf-8")
    assert data.decode("utf-8") == line
    assert 1 <= len(line) <= 200, f"char count {len(line)} outside 1..200"
    assert line.strip(), "line is only white space"
    # Brief: one line naming a date and a funny reason; the date digits
    # must really read the same backwards, and the punch closes the line.
    assert "\n" not in line and "\r" not in line
    assert line == line.strip(), "edge padding present"
    digits = "03022030"
    assert digits == digits[::-1], "date digits must be a palindrome"
    assert line.startswith("03/02/2030:"), "must open with the date"
    assert line.endswith("un-happens."), "punch word must close the line"
    return data


def main() -> None:
    data = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
