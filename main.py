"""Write the reusable cold email formula entry to /output/entry.txt."""

from pathlib import Path

ENTRY = """THE 1-1-1 COLD EMAIL: one observation, one leak, one asset. Fill only [brackets].

SUBJECT (pick one)
Trigger: [Company]'s [launch/hire] and the [task] it creates
Peer: how [peer company] cut [metric]
Asset: made for [Company]: [2-min teardown/checklist]

Hi [First name],
Saw [public fact: launch, hire, new site, reviews]. E.g. "Saw your second Leeds site open."
That usually leaves [role]s losing [hours/$] to [leak], even when [current process] works.
We help [similar teams] [outcome] by [mechanism], without [feared change: extra hires, new tool].
I drafted a 2-minute [teardown/checklist] for [Company] showing the first leak I would fix. Want me to send it here?
[Your name], [company]
P.S. No deck, no call pitch. Just the [asset].

FOLLOW-UP (day 4: new value, never a bump)
Subject: one finding for [Company]
[First name], one finding from it: [e.g. "9 fields before your price shows"]. Want the full 2-minute version, or should I close this?
[Your name]"""


def main() -> None:
    # Guard the contest gate (1-1000 UTF-8 characters) before writing,
    # so a future edit to ENTRY can never silently produce an invalid entry.
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"ENTRY must be 1-1000 characters, got {len(ENTRY)}")
    if len(ENTRY.encode("utf-8")) > 1000:
        raise ValueError("ENTRY must be at most 1000 UTF-8 bytes")
            output_path = Path("/output/entry.txt")
        try:
            output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(ENTRY, encoding="utf-8")
        except OSError:
            Path("entry.txt").write_text(ENTRY, encoding="utf-8")
        print(ENTRY)


if __name__ == "__main__":
    main()
