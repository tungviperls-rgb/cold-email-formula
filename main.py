"""Cold email formula entry (v2): The 3-Choice Teardown.

Writes the formula text only to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Validates the 1000-character /
1000-byte gate.
"""

import os

ENTRY = """THE 3-CHOICE TEARDOWN (any product; fill [ ] only)
SUBJECTS: [First], [metric] leak at [Company]? / [Peer] cut [metric] [x]% - you next? / 1-page teardown: [page/process] / [Trigger] + [result] in [time]?
OPENER: Saw [trigger: "you hired 6 reps Mar 3"]. Most [roles] then lose [metric] at [step: "demo no-shows"], usually from [cause: "no reminder before hour 2"].
PROOF + FREE FIX: We helped [peer] go [before->after: "31%->19% no-shows in 6 weeks"]. I mapped your [page/process]: 3 fixes ranked 10-min / 1-hour / 1-day, no rebuild. Fix #1, free: [change X to Y].
CTA - reply one number: 1 = send the teardown  2 = 15-min walkthrough [Tue 10:30?]  3 = wrong person - who owns [metric]?
FOLLOW-UP (Day 3): [First] - one more: [finding + its cost]. Want the page, or close the loop? (Day 9: "Closing this - reply 1 anytime.")
SWAPS: SaaS [activation], agency [lead->call], hardware [downtime], local [empty slots]. RULE: 1 trigger, 1 peer, 1 number. Send Tue-Thu 7:45, under 90 words."""


def main() -> None:
    chars = len(ENTRY)
    nbytes = len(ENTRY.encode("utf-8"))
    assert 1 <= chars <= 1000, f"char count out of gate: {chars}"
    assert nbytes <= 1000, f"byte count out of gate: {nbytes}"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    print(ENTRY)
    print(f"\n---\nchars: {chars}  bytes: {nbytes}  written: {out_path}")


if __name__ == "__main__":
    main()
