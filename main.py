#!/usr/bin/env python3
"""Cold Email Formula v6 - builder session, optimization of the live entry.

Brief: a reusable cold-email formula any sales team can send for any
product - a few subject variants, a personalized opener with clear
placeholders, one clear CTA, one short follow-up, copy-paste with a
few blanks filled in seconds. Pairwise judge (veteran B2B copywriter)
scores, in order: (1) on-brief + copy-paste ready for any product,
(2) subjects distinct/specific/short/phone-readable, no vague
clickbait, (3) opener 1-2 sentences, placeholders fillable in
seconds, (4) CTA one single low-friction ask with a clear next step,
(5) follow-up + wording copy-paste ready, no spare placeholders or
jargon, works in any market. Length is not scored; gate is 1-1000
characters, team rule: bytes AND characters both <= 995, pure ASCII.

History NOT retried: v1 1-1-1 observation/leak/asset; v2 3-Choice
Teardown (free fix, reply 1/2/3); v3 Their Words, Your Math (quote
prospect + leak math, round-2 #1641/6417, 0.536); v4 The Forward
Test (email built to forward to the boss); v5 live, The 30-Day
Trigger Window (send within 48h of a public change, reply PLAN,
Day-6 second signal, 5 trigger swaps, 942 chars). Neighbours above:
trigger+proof+two doors, proof-first one-word reply, ninety-second
map, trigger/peer proof/reply send. Lesson: trigger + proof +
one-word reply is the crowded floor, so v6 needs a different central
mechanism that still fills in seconds.

Internal contest: 14 genuinely different mechanisms, blind-scored
/5 on judge criteria A-E plus F = distance from the crowded floor.
Scores are A B C D E F = total /30.

 1. Correction Invite - guess their current way, invite a one-line
    correction; a correction starts a conversation, a confirmation
    earns the fix.                       5 5 5 5 4 5 = 29 WINNER
 2. Customer's Chair - write as their customer who just hit one
    observed friction; CTA: want the notes? Vivid, but needs a
    mini-audit before sending and transfers worst to pure B2B tools.
                                           4 5 5 4 4 5 = 27 runner-up
 3. Before-You-Buy Checklist - 3 checks to run before buying the
    category, even from a rival; follow-up gives check 1 free.
    Trust-building, but the pitch arrives late and subjects drift
    toward content marketing.            5 4 4 4 5 4 = 26
 4. Unsent Draft - pre-write a small piece of their outcome, CTA
    reply and I paste it here, no attachment. Strong proof, but it
    is proof-first like the neighbours and costs real work per send.
                                           4 5 4 5 4 3 = 25
 5. One-Number Diagnosis - reply 1-5 rating your process, get the
    fix matched to your score. Interactive, but a numbered reply is
    v2's 3-Choice in new clothes.         5 4 4 5 4 2 = 24
 6. Wrong Door - ask who owns the process, one-name reply. Very low
    friction, but no value is shown, so it reads evasive and the
    formula barely sells anything.        4 5 4 5 3 4 = 25
 7. Permission Slip - ask permission to send a 2-minute teardown.
    Clean, but permission asks are now a recognised cold-email tic.
                                           5 4 4 4 4 2 = 23
 8. 90-Second Swap - trade 90 seconds of theirs for a worked
    example. Micro-commitment is real, yet 90-second maps already
    sit above us on the board.            5 4 4 4 4 2 = 23
 9. Cost Receipt - fill-in arithmetic of what the old way costs per
    month. Concrete, but it is v3's leak math without the quote.
                                           4 4 4 4 4 2 = 22
10. Peer Same-Size Proof - a named peer of their size and result.
    Credible, and exactly the crowded trigger+proof floor.
                                           5 4 4 4 4 1 = 22
11. Empty Chair - rival does X, your chair is empty. Specific, but
    needs competitor research per prospect and can sound like a
    threat.                               4 4 4 4 3 3 = 22
12. Scorecard Audit - sender grades their public setup 6/10, two
    fixes named. Specific, but grading strangers invites argument
    and pre-send work.                    4 5 4 4 3 3 = 23
13. Steal-This Template - give away a usable template, no strings.
    Generous, but the CTA is weak and templates suit content-led
    products only.                        4 4 4 3 4 3 = 22
14. Breakup With Gift - closing-the-file note plus one useful
    asset. A known last-touch pattern; as a first formula it spends
    the breakup before any conversation.  4 4 3 4 4 2 = 21

Why the winner beats the runner-up: Customer's Chair is the most
vivid opener in the set, but it asks the sender to mystery-shop the
prospect first and fits awkwardly when the product has no customer
journey to walk. Correction Invite needs one public detail and one
guess - both fillable in seconds for any product - and its single
ask (correct me, one line) is lower friction than asking to receive
notes, while every part (subjects, opener, CTA, follow-up) serves
the one mechanism instead of stacking proof on a trigger.

Why it beats v5 (30-Day Trigger Window): v5 only fires inside 48h
of a public change and its reply-PLAN ask sits on the crowded
trigger+proof+one-word floor. Correction Invite can be sent any
day, to any prospect whose current way can be guessed in one line;
the reply is information only the prospect has, so answering feels
like correcting the record, not accepting a pitch. Same copy-paste
shape, wider send window, different reply psychology.
"""

import os
from pathlib import Path

ENTRY = """THE CORRECTION INVITE
Use when you can guess their current way in one line. People ignore pitches; they correct mistakes.

SUBJECTS (pick 1)
1. Still on [old way], [Name]?
2. [Company] + [old way]?
3. Guessing wrong on [process]?

Hi [Name] -
Saw [one public detail] at [Company], so I am guessing [process] still runs on [old way]. Am I wrong?
If I am right: we help [role]s cut [pain metric] without [feared hassle], usually in [timeframe].
Reply with what you use now - one line is fine. If it is still [old way], I will send the 2-minute fix for it.
- [Your name]

FOLLOW-UP (Day 4)
[Name], closing the loop: if [old way] is gone, tell me what replaced it. If it still runs [process], say so and I will send the 2-minute fix today.

FILL IN 30 SECONDS: [old way] = spreadsheets / manual emails / [rival tool]; [pain metric] = follow-up time / no-shows / reporting hours.
RULE: one guess, one ask, no link. A correction starts a conversation; a confirmation earns the fix."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    char_count = len(ENTRY)
    byte_count = len(ENTRY.encode("utf-8"))
    assert ENTRY.isascii(), "entry must be pure ASCII"
    assert 1 <= char_count <= 1000, f"character gate failed: {char_count}"
    assert 1 <= byte_count <= 1000, f"byte gate failed: {byte_count}"

    out_path = output_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")

    print(ENTRY)
    print()
    print(f"characters: {char_count}")
    print(f"bytes: {byte_count}")
    print(f"written: {out_path}")


if __name__ == "__main__":
    main()
