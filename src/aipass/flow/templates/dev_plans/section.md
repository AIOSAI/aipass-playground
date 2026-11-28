# {plan_number}: {subject}

Tag: {tag}

> Dev section plan: one topic of a larger design.

**Master:** DPLAN-____ (fill in on creation; the master lists this plan under Sections)

---

## What is a dev section plan?

One chapter of a design whose table of contents is a dev master plan (`drone @flow create . "Subject" master dplan`). Everything about the topic is here or one step away.

- **Now** is the current, clear state: what is ruled, the shape so far, what is open. Rewrite it when the topic moves. It should read in a minute.
- **Phases** keep the history, newest first. The newest phase is the running record: dated notes as the talk happens (the owner's words, what was measured, what was tried). When the shape changes, rewrite Now and start a new phase; the old one stays below. Early phases are messy on purpose: many ideas, some dropped. Later phases are closer to what gets built. Nothing is deleted.
- **Files** lists every file that belongs to this topic, one line each saying what it holds: research reports, briefs, boards, mock folders, the part of an older plan it grew from. List a file the moment it is made.
- **When this plan gets long** (about 300 lines): move the older phases into a file beside the research (`docs.local/{plan_number}_phases.md`), list it under Files, keep Now and the newest phase here.
- **Tell the master:** a new phase, a ruling or a closed question is also one line there.

**Finished = closed**: `drone @flow close {plan_number}`. The master keeps the row with what this section concluded.

---

## Now

### Ruled

### Shape so far

### Open

## Phases
<!-- newest first: ### Phase N -- from date to date -- then the text, or a pointer to the file that holds it -->

## Files

| File | What it holds |
|------|---------------|

---
*Created: {today}*
*Updated: {today}*
