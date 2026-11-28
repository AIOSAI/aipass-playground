# {plan_number}: {subject}

Tag: {tag}

> Dev master plan: the table of contents of one large design.

---

## What is a dev master plan?

A design too large for one DPLAN, discussed over days and not finished in steps, gets a master. The master is a **directory and nothing else**: what is ruled, what is open, and one row per section. All thinking, research and history live one layer down.

**Three layers, each one deeper:**

1. **This master** -- one line per ruling, per open question, per section.
2. **Section plans** -- one topic each (memory, agents, research): `drone @flow create . "Topic" section dplan`. A section holds the current state of its topic, its phases and the list of its files.
3. **Files** -- research reports, briefs, boards, mock folders. Each is listed in its section with one line saying what it holds.

**How to use it:**

- **Working on a topic:** read this master, take the section's plan number from the table, open that file directly. Never search for it.
- **"Get all the context on X":** this master, then X's section plan, then every file that section lists.
- **New thinking** goes into the section plan, never here. Here you add or change one line.
- **A new topic** gets a section plan and one row under Sections. A file that fits no section gets a section first.
- **A ruling** is one line with its date and its section. An open question is one line; when the owner rules, move it from Open to Ruled.
- **Memory entries** (`.trinity`) about a topic name its section plan number, so the next session goes straight to the file.
- **A settled section** is closed; its row stays, marked closed, with what it concluded.

**Keeping it slim:** no counting on every edit. At each audit, look at the length. Past about 150 lines, fold settled sections into one row, or give a part that has grown into its own design a master of its own and keep one row for it here.

**Audit every few days:** read this master against the section plans. Is every section listed? Is every line still true? Is every open question still open? Is every file in a section's list? Fix, then add a dated line under Audits. The method is on trial too: note what works and what does not, and change this template.

**Finished = closed**, like any plan, once its sections are closed: `drone @flow close {plan_number}`.

---

## Ruled
<!-- one line each: date -- the ruling -- section plan -->

## Open
<!-- one line each: the question -- who answers -- section plan -->

## Sections

| Plan | Topic | Phase | Where it stands, in one line |
|------|-------|-------|------------------------------|

## Other places
<!-- what belongs to the whole design, not one section: boards, mock folders, the original record -->

## Audits
<!-- date -- what was checked, what was fixed -->

---
*Created: {today}*
*Updated: {today}*
