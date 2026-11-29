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
- **A ruling is written in three places in the same turn:** the section's log, the section's Now, and one line here. A log line alone feels recorded while the parts a reader opens first stay old.
- **Keep the living views current.** Drawings, boards and mock folders are listed in one table under Living views. When a ruling or a lean changes what a view shows, update the view in the same turn and change its "current as of" cell. A view that is behind says so in that cell. Keep each view's source somewhere that survives a reboot and name the place.
- **A mock folder is planted as you talk.** When a piece is discussed, put a named placeholder file where it would go, with one line in the folder's README saying what it holds, in the same turn. Keep one mock, changed in place, and draw it as a clean machine with only the thing being built installed (its top folder is the machine, then the home and the real paths), so every piece sits where it will land; today's machine and old systems stay out of it. No second copy or numbered versions: an alternative is drawn inside it and marked open, and a retired copy goes to the archive.
- **A section that holds two topics is split** once the second has its own drawing or its own reports. Its dated record stays where it was written; the new section points at it.
- **Memory entries** (`.trinity`) about a topic name its section plan number, so the next session goes straight to the file.
- **A settled section** is closed; its row stays, marked closed, with what it concluded.

**Keeping it slim:** no counting on every edit. At each audit, look at the length. Past about 150 lines, fold settled sections into one row, or give a part that has grown into its own design a master of its own and keep one row for it here.

**Audit at the end of each working day while the design is moving, every few days once it is quiet:** read this master against the section plans. Is every section listed? Is every line still true? Is every open question still open? Is every ruling in a section's log also in its Now and here? Is every row under Living views current? Is every file in a section's list? Check that last one by listing the folder, never from memory. Fix, then add a dated line under Audits. The method is on trial too: note what works and what does not, and change this template.

**Finished = closed**, like any plan, once its sections are closed: `drone @flow close {plan_number}`.

---

## Ruled
<!-- one line each: date -- the ruling -- section plan -->

## Open
<!-- one line each: the question -- who answers -- section plan -->

## Sections

| Plan | Topic | Phase | Where it stands, in one line |
|------|-------|-------|------------------------------|

## Living views
<!-- what the owner looks at: drawings, boards, mock folders. One row each. History of a view lives in its section's log, never here. -->

| View | Where | Current as of | Section |
|------|-------|---------------|---------|

## Other places
<!-- what belongs to the whole design, not one section: the original record, research folders, reference repos, related plans. One line each, no history. -->

## Audits
<!-- date -- what was checked, what was fixed -->

---
*Created: {today}*
*Updated: {today}*
