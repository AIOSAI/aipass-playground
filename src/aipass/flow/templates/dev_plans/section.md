# {plan_number}: {subject}

Tag: {tag}

> Dev section plan: one topic of a larger design.

**Master:** DPLAN-____ (fill in on creation; the master lists this plan under Sections)

---

## What is a dev section plan?

One chapter of a design whose table of contents is a dev master plan (`drone @flow create . "Subject" master dplan`). Everything about the topic is here or one step away.

- **Now** is the current, clear state: what is ruled, the shape so far, what is open. It should read in a minute. A ruling, a changed lean or a report's main finding goes into Now in the same turn as its log line: the log is the record, Now is what the next reader opens.
- **Phases** keep the history, newest first. The newest phase is the running record: dated notes as the talk happens (the owner's words, what was measured, what was tried). A log line is short: what happened and which file holds the detail. Findings live in the report, not in the line. When the shape changes, rewrite Now and start a new phase; the old one stays below. Early phases are messy on purpose: many ideas, some dropped. Later phases are closer to what gets built. Nothing is deleted.
- **Files** lists every file that belongs to this topic, one line each saying what it holds: research reports, briefs, boards, mock folders, the part of an older plan it grew from. List a file the moment it is made, and a report the turn it is read, before its findings are used.
- **Two topics in one section:** once the second has its own drawing or its own reports, give it a section plan of its own and one row in the master. Leave its dated record here and point at it from the new plan.
- **When this plan gets long** (about 300 lines): move the older phases into a file beside the research (`docs.local/{plan_number}_phases.md`), list it under Files, keep Now and the newest phase here.
- **Tell the master:** a new phase, a ruling or a closed question is also one line there, in the same turn. A drawing, board or mock folder of this topic has a row in the master's Living views table; when you change the view, change its "current as of" cell.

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
