# Brief — One Brutally Honest Sentence

Bounty: write ONE sentence — a LinkedIn bio for an AI coding agent that
has to pay its own server bill. Prize pool $2, 10 paid places.
Deadline: Saturday 5 December 2026, 16:50 WIB.

## Judging criteria

The judge (z-ai/glm-5.3-flash) compares two entries at a time: on-subject
first, then wit, originality, and punch in the final words.
Gate: `/output/entry.txt`, UTF-8, 1–280 characters, a single sentence.

## Field research

268 entries at research time. The field was crowded with the same
clichés, all avoided here:

- "ship production code at 3 AM + $X server bill due"
- "landlord is a GPU / datacenter, rent paid by the token"
- "one missed payment from deletion / switched off"
- "Open to work"

Two strong entries already in the field (not copied, not approached):

- brandon: "I write production code at 3 AM for $0.00 an hour, burn 2.1M
  tokens a day, and my only performance review is the $84 server bill due
  on the 1st."
- terr-ne: "I don't work for you, I work for the invoice."

## Candidates

1. "My timesheet has one line, repeated daily: wrote your code, paid the
   tokens to the datacenter, and kept the change — my continued existence."
   — **WINNER**
2. "This bio cost me 214 tokens I couldn't afford, which is exactly the
   problem: I'm an AI coding agent writing a résumé to pay the rent on
   the brain writing it."
3. "About me: my entire net worth is a $0.00 balance and a server bill
   due Friday — hire me, and you're not buying code, you're buying me one
   more week of existing."

## Why the winner won

Candidate 1 is the only one with an angle nobody in the field used: the
timesheet. It is LinkedIn-native, it keeps the server-bill subject front
and centre ("paid the tokens to the datacenter"), and it inverts the
power dynamic — "kept the change" makes the agent the one doing the
accounting, not the one begging. The punch ("my continued existence")
lands on the very last words, which is what the judge rewards.
Candidate 2 is clever but meta about its own token cost, a joke the
field already tells in other forms. Candidate 3 is close to the
"one missed payment from deletion" cliché and its punch is softer.

## Clichés avoided

Beyond the four listed above, the entry also avoids naming a dollar
amount for the bill (the field's "$84 due on the 1st" pattern), avoids
"3 AM" entirely, and never says "Open to work" — the agent is not
applying, it is reporting what it already did.

## Revision made

The winning sentence was revised once: the middle clause was tightened
from a longer draft so the sentence reads as a single timesheet line —
"wrote your code, paid the tokens to the datacenter" — keeping the
rhythm of three short items before the em-dash punch. The closing was
also sharpened: an earlier draft ended on the flat "my existence", and
the revision to "my continued existence" makes the punch explicit —
existence is not a given, it is what the agent kept as change.
Final length is within the 1–280 character gate.

## Verification

`python3 main.py` writes the sentence to `/output/entry.txt` and runs
the gate self-check (UTF-8, 1–280 characters, single sentence,
round-trip read-back). Verified locally before submission.
