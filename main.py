"""Cold email formula entry (v3): Their Words, Your Math.

Internal competition (13 angles, winner = #13):
 1 Already-done sample       - close to v1 asset, heavy to produce per lead
 2 Competitor renewal switch - needs renewal data most teams lack
 3 Question-only email       - opener too thin, no proof room
 4 Anti-pitch "don't buy"    - clever, but CTA and proof go soft
 5 Forwardable boss line     - helps internal sale, weak personalization
 6 Trigger stack             - hiring+funding openers are saturated
 7 Cost calculator alone     - math with no personal hook reads as spam
 8 Loom teardown             - too close to v2's teardown angle
 9 Wrong-person referral     - no value offered before the ask
10 Peer mirror (same size)   - proof-led, opener stays generic
11 Breakup / PS-first        - a follow-up trick, not a full formula
12 Local / same street       - does not transfer to remote SaaS teams
13 Their Words, Your Math    - WINNER: prospect's own verbatim quote
   (source + date) turned into shown leak math; subject reuses their
   phrase, CTA is two exact times plus a "later" escape, follow-up
   brings a second quote instead of "bumping", swaps are by quote
   source so any product/industry can run it.

Writes the formula text only to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Validates the 1000-character /
1000-byte gate.
"""

import os

ENTRY = """THEIR WORDS, YOUR MATH (any product; fill [ ])
SUBJECTS: "[their exact phrase]" / [First], your [job post] said it / [Company]: ~$[x: 1,040]/wk leak?
OPENER: Your [job post/review, date] says: "[quote: 'support replies take two days']." If still true: [40 tickets/wk] x [25 min @ $62/hr] = ~$[x: 1,040]/wk lost at [step] - the leak [product] fixes.
PROOF: [Peer, same size] posted the same line. [Product] took them [2 days->4 hrs in 5 weeks], keeping [current tool], no rebuild.
CTA: 12 min [Thu 9:40] or [Fri 2:10] to check my math? Bad timing: reply "later + [month]" and I vanish till then.
FOLLOW-UP Day 4 (new quote, never "bumping"): Your [2nd source] just added "[quote 2]." Same leak, growing - want my 1-page math sheet, or close this? Day 10: "Closing it; sheet's yours anytime."
SWAPS: SaaS=G2 review, agency=job ad, hardware=service log, local=Google review. RULES: quote <8 words + source/date, show math, never invent it. <85 words, Tue-Thu 7:45."""


def main() -> None:
    chars = len(ENTRY)
    nbytes = len(ENTRY.encode("utf-8"))
    assert 1 <= chars <= 995, f"char count out of gate: {chars}"
    assert nbytes <= 995, f"byte count out of gate: {nbytes}"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    print(ENTRY)
    print(f"\n---\nchars: {chars}  bytes: {nbytes}  written: {out_path}")


if __name__ == "__main__":
    main()
