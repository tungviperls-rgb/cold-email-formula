"""Cold email formula v4 - internal competition (12+ genuinely different angles).

Angles considered and why each lost to the winner:
 1. Forward Test (WINNER) - email built to be forwarded to the boss unchanged;
    solves the hidden blocker: your reader is rarely the final approver.
 2. Boss-Proof One-Pager - strong, but asks for an attachment nobody opens cold.
 3. Swap Their Headline - vivid rewrite, too copywriting-specific to transfer.
 4. Cost-of-Waiting Clock - urgency math, but reads as pressure without proof.
 5. Permission Sample - polite opt-in, yet delays value by one extra reply.
 6. Competitor Gap Map - sharp, risks sounding like gossip about rivals.
 7. Trigger-to-Timeline - timely, but timeline claims age badly across products.
 8. Objection Pre-empt - handles price/security, leads defensive instead of useful.
 9. Micro-Audit Scorecard - concrete score, needs data the sender may not have.
10. Peer Mirror - social proof first, weak when no similar customer exists yet.
11. Two-Sentence Trial - ultra-short, too thin to carry pilot scope and proof.
12. No-Meeting Demo - removes friction, still centers the seller's product tour.
13. Internal Champion Script - close cousin of winner, but script feels staged;
    a forwardable block is copy-paste ready with zero rehearsal.

Winner logic vs generic templates: subject carries trigger/result, opener
proves research with a filled example, the forward block (problem, cost,
mechanism, peer result, pilot scope, setup, no-friction) sells internally
while the seller is absent, one-word CTA removes meeting friction, and the
follow-up offers a swap or a clean close. Six blanks to fill, any product.
"""

import os
from pathlib import Path

ENTRY = """THE FORWARD TEST: write it so they can forward it

Subjects (pick 1): {first}, {pain} at {company}? / {trigger} -> {result} / forward-ready: {pilot} for {team}

Hi {first} — saw {trigger: hiring 3 SDRs / opening Austin office}. Teams then lose {leak: ~30% of demos to no-shows} before pipeline starts.

So I wrote this to forward, not pitch:

— FORWARD THIS —
{company} loses ~{cost: $18k/mo} to {problem}. {product} fixes it by {mechanism: auto-reminders + one-tap reschedule}. {peer: a 40-rep SaaS team} cut no-shows 31% in 3 weeks. Pilot: {scope: 1 team, 14 days}, live in {setup: 1 day}, no {friction: new login / IT ticket}.
— END —

Fill 6 blanks, delete the rest. Want the 1-page pilot with {company}'s numbers? Reply SEND and I'll send it today — no call needed.

Follow-up (day 3): {first}, still worth forwarding? I can swap in {peer}'s exact numbers, or close the loop — either reply works.

Transfers anywhere: swap trigger, leak, peer, pilot — structure stays."""

MAX_CHARS = 1000
MAX_BYTES = 1000


def main() -> None:
    chars = len(ENTRY)
    byte_count = len(ENTRY.encode("utf-8"))
    assert chars <= MAX_CHARS, f"char gate exceeded: {chars} > {MAX_CHARS}"
    assert byte_count <= MAX_BYTES, f"byte gate exceeded: {byte_count} > {MAX_BYTES}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    out_file = output_dir / "entry.txt"
    out_file.write_text(ENTRY, encoding="utf-8")

    print(f"entry: {chars} chars, {byte_count} bytes (gate {MAX_CHARS}/{MAX_BYTES})")
    print(f"wrote {out_file}")


if __name__ == "__main__":
    main()
