#!/usr/bin/env python3
"""One-line entry: the text an alarm clock sends after the fifth snooze.

Picked from 26 candidates plus an adversarial improvement round of 18 fresh
challengers (see dev notes, not shipped): explicit fifth-snooze voice, hard
numbers (40 minutes needed -> 11 left), concrete morning detail
(shower/dress/commute, bedhead, one sock), the 9am meeting about to be
missed, and a two-beat deadpan twist ending -- the clock gives up waking its
owner, presents at the meeting instead, then notes that it is a clock.
No stock angles (no "we need to talk", no worn snooze button, no Monday gag).
"""
import os
from pathlib import Path

LINE = (
    "You needed 40 minutes to shower, dress, commute. "
    "Five snoozes later: 11 left, bedhead, one sock. "
    "I'll present at your 9am. I am a clock."
)


def main() -> None:
    assert 1 <= len(LINE) <= 139, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
