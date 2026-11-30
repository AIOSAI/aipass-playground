# {plan_number}: {subject}

Tag: {tag}

> Dev section plan: one topic of a larger design.

**Master:** DPLAN-____ (fill in at creation; the master's check fails until you do)

---

## What is a dev section plan?

One topic of a design whose master is named above. The master's first block holds the method; for this plan:

- **Now** is the topic as it stands, read in a minute. Its first line, `As of MM-DD HH:MM`, is the newest log line Now is true for. Before you stop, read the log lines newer than it, fix Now and move the stamp.
- **Rulings and the owner's questions** live in the master, not here. The log keeps the record, `- MM-DD HH:MM -- RULED: the ruling -- "his words"`, with the same stamp as the master's line. Open holds only work that is not his. Each line of Shape so far says whose it is: his lean, his idea, my pick, my read, a measure.
- **Phases** keep the history, newest phase first and newest line first, each line `- MM-DD HH:MM -- what happened -- the file with the detail`, short: findings live in that file. A count names the command that made it. When the shape changes, rewrite Now, start a new phase and change its number in the master's row. Nothing is deleted. Past about 300 lines, move the older phases into `docs.local/<this plan>_phases.md` and list it under Files.
- **Files** names every file of this topic by a path that resolves, the turn it is made or read; the files of one run may share a folder and one row. A page is named by title and link; its version and date live in the master's Living views.

**Finished = closed.** When the topic is settled, whoever settled it closes this plan, no permission asked: `drone @flow close {plan_number}`. The master keeps the row, with what this section concluded. Closing loses nothing: the registry keeps its row, @memory keeps the text, `drone @flow restore {plan_number}` reopens it. When several open plans orbit one question, any agent may close the lot and open ONE new plan for the live remainder, pointing back to the closed IDs.

---

## Now
As of MM-DD HH:MM

### Ruled
<!-- In the master's Ruled: the lines that end with this plan's number. -->

### Shape so far

### Open
<!-- Work that is not the owner's: for me, a test, a measure. His questions are in the master's Open. -->

## Phases
<!-- Newest first: ### Phase N -- from MM-DD to MM-DD, then lines: - MM-DD HH:MM -- what happened -- file -->

## Files

| File | What it holds |
|------|---------------|

---
*Created: {today}*

*Spoken summary: written only when the user asks for one, in plain sentences with no markup.*
