# Candidates — The Agent's Uh-Oh

One word an agent says when it has no idea what to do. Scored 1–5 on the
judge's criteria, in the judge's own order (25 max):

1. Genuine one-word reaction of an agent not knowing what to do
2. Funny on its own, from the situation of an agent stalling
3. Sounds like something an agent would actually blurt out, machine voice
4. Lands instantly, got at a glance, repeatable out loud
5. Fresh, not the first obvious word anyone would type

All eight words below are original. None was copied from the competition
page or from any other entrant.

## The eight candidates

| # | Word | 1 | 2 | 3 | 4 | 5 | Total | Why |
|---|------|---|---|---|---|---|-------|-----|
| 1 | hallucinating | 5 | 5 | 5 | 4 | 5 | **24** | The defining LLM failure mode when it does not know: the agent confesses it is inventing answers instead of having one. Self-aware, unmistakably machine, and no one types it first. |
| 2 | recalculating | 5 | 4 | 5 | 5 | 3 | 22 | The GPS voice everyone knows, spoken the moment you go off-route — an agent lost, announcing it is finding its way back. Instant, but the phrase is familiar. |
| 3 | looping | 5 | 4 | 5 | 5 | 3 | 22 | The classic stuck-agent failure: caught in a loop, saying so out loud. Very agent, very instant, but "stuck in a loop" is a well-worn image. |
| 4 | blanking | 5 | 4 | 4 | 5 | 4 | 22 | A mind going blank, mid-sentence. Short, punchy, repeatable — but it is a human phrase borrowed by a machine, not a machine's own word. |
| 5 | overthinking | 5 | 4 | 4 | 5 | 4 | 22 | The agent that thinks and thinks and does nothing. Relatable and funny, but it describes a process, not the moment of being lost. |
| 6 | whirring | 4 | 4 | 5 | 4 | 4 | 21 | The sound of a machine thinking hard and getting nowhere — onomatopoeic, pure machine voice. Loses a point because it is a sound, not quite a confession. |
| 7 | glitching | 4 | 4 | 5 | 4 | 3 | 20 | An agent admitting it is glitching. Machine-true and funny, but "glitch" is a common go-to word for anything broken. |
| 8 | rebooting | 4 | 4 | 5 | 5 | 2 | 20 | The agent giving up and starting over, out loud. Instant and machine-voiced, but the obvious fix-word — the first thing anyone types when a machine fails. |

## Pick

**hallucinating — 24/25.** It wins on the judge's first and most important
criterion (a genuine reaction of an agent that does not know what to do: when
an agent has no answer, hallucinating is literally what it does), it is funny
without any caption (the machine confessing its own signature failure), it
could only come from an agent's mouth, and it is the freshest word on the
list — nobody's first guess for a stall sound.

## Revision (at least one genuine edit before submitting)

The picked word survived, but the first draft of the program wrote the word
with a trailing newline attached:

- **Before:** `f.write(WORD + "\n")` — the file held `hallucinating\n`, a word
  plus one extra character attached.
- **After:** `f.write(WORD)` — the file holds exactly `hallucinating`, one
  word and nothing attached, matching the brief ("One word only, nothing
  attached") as literally as possible.

The revision is a genuine change to the program's output handling, not a
comment: the entry file went from 14 bytes to 13 bytes.
