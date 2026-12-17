#!/usr/bin/env python3
"""Cold email formula v5: The 30-Day Trigger Window.

Writes the formula to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints it to stdout.
"""

import os
from pathlib import Path

ENTRY = """THE 30-DAY TRIGGER WINDOW
Email within 48h of a public change, before budget locks.

SUBJECTS
1) [Trigger] at [Company]: 30 days?
2) Congrats on [trigger] - [pain] next?
3) [New team/site/launch] + [pain]?

OPENER
Saw [Company] [hired 4 AEs/opened Austin/launched X] ([source/date]). First 30 days, [peer teams] usually hit [bottleneck] while [process] is still easy to change.

BODY
We help [peer type] fix [bottleneck] by [mechanism in 6 words]. [Peer] cut [metric] 31% in 3 weeks, no [rip-out/new hire]. Step one for [Company]: [tiny deliverable] on your existing [tool/data].

CTA
Reply PLAN for a 1-page 30-day map for [Company]. No call needed - worth a look?

FOLLOW-UP DAY 6 (new signal, never "bumping")
[Name], [job post/review/post] suggests [bottleneck] is live. Send the map or close the file? Reply SEND or CLOSE.

SWAPS
Hiring>ramp | Expansion>local pipeline | Funding>spend efficiency | New leader>90-day win | Launch>adoption"""


def main() -> None:
    char_count = len(ENTRY)
    byte_count = len(ENTRY.encode("utf-8"))
    assert char_count <= 1000, f"entry too long: {char_count} chars"
    assert byte_count <= 1000, f"entry too long: {byte_count} bytes"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

    print(ENTRY)
    print(f"\n[{char_count} chars / {byte_count} bytes]")


if __name__ == "__main__":
    main()
