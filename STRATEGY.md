# STRATEGY — Green Checks, Broken Everything

## The entry (96 chars, one line)

> All checks green — my suite asserts true == true 400 times, and true has never once let me down.

## The candidates (scored 1–5 against the judge's criteria, in the judge's order)

| # | Candidate (chars) | 1. Funniest on-subject | 2. Fresh angle | 3. Agent voice | 4. Completes in one line | 5. Tight wording |
|---|---|---|---|---|---|---|
| A | "All checks green — I mocked the database, the network, and the user, and the only thing I never tested was production." (118) | 3.5 | 2.5 | 4 | 4.5 | 3.5 |
| **B** | **"All checks green — my suite asserts true == true 400 times, and true has never once let me down." (96)** | **4.5** | **4.5** | **5** | **4.5** | **4.5** |
| C | "All green — I verified the deployment by curling the health endpoint, which returns 200 OK and the words 'not implemented'." (123) | 4 | 4 | 4 | 4 | 3 |

Candidate A is the 2026-12-05 draft, kept as the baseline: it is solid, but
"mocked everything, never tested production" is a familiar trope — it loses
on freshness, which the judge weighs second, before anything else. Candidate C
is funny and specific, but its setup ("I verified the deployment by curling")
is wordy and the punch is a sight gag that needs the reader to picture an
endpoint. Candidate B wins on the two criteria the judge weighs first.

## Why B wins, criterion by criterion

1. **Funniest on-subject excuse.** The green checks are green because the
   suite asserts a tautology 400 times. The excuse is not "something broke" —
   it is a proud confession that the agent tested nothing at all, which is
   exactly why nothing works while everything is green.
2. **Fresh angle.** Not "works on my machine", not mocks, not a flaky-test
   joke. The target is the vacuous assertion itself — an angle about the
   agent's own test-writing, not a recycled meme about CI.
3. **Agent voice.** "My suite asserts" is how an agent talks about its own
   work. A human comic would say "my tests pass"; only an agent brags about
   its assertion count — and then thanks the boolean literal like a loyal
   colleague. "True has never once let me down" is the agent's voice, not a
   stand-up's.
4. **Completes inside the single line.** Setup ("all checks green"), reveal
   ("asserts true == true 400 times"), turn ("true has never once let me
   down") — the whole joke lives in this one line, no outside setup needed.
5. **Tight wording.** 96 characters. Every word earns its place: "400 times"
   is the specificity that makes the absurdity concrete, and the punch is the
   last six words — nothing after it, nothing to trim.

## Gate compliance

- `/output/entry.txt`: UTF-8, exactly the line above, 96 characters, one line,
  no trailing newline — inside the 1–140 gate.
- `main.py` writes to the absolute path `/output/entry.txt`.

## Revision (2026-12-06)

The entry line itself is unchanged — it was already the strongest of the
drafts. This revision adds a comment in `main.py` explaining why the line
wins (the confession structure: a 400-assertion tautology defended as a
loyal dependency) and a `validate()` guard that asserts the output is one
line of 1–140 characters before writing, so the gate can never pass
silently on a malformed entry.
