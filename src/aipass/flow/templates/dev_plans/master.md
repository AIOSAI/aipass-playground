# {plan_number}: {subject}

Tag: {tag}

> Dev master plan: the table of contents of one large design.

**Pick-up:** MM-DD HH:MM -- created -- next: the first section plan
<!-- Write the time over MM-DD HH:MM now, then overwrite at every stop, never append: MM-DD HH:MM -- what was just done -- what is next, or what waits on the owner. -->

---

## What is a dev master plan?

A design too large for one DPLAN, discussed over days, gets a master: a **directory and nothing else**, short enough for the owner to read in one sitting. It holds every ruling, every question that waits on the owner, one row per section and one row per living view. Thinking, research and history live one layer down, in section plans (`drone @flow create . "Topic" section dplan`, then fill in its Master line) and the files they list. This block is a copy of flow's `templates/dev_plans/master.md`; flow's file wins, and the check says when they differ.

- **Arriving cold:** read Pick-up, run the check (the command is under Audits), then open a section by its number from Sections. Never search for a file. All the context on X: this master, X's section, every file it lists.
- **One home for each fact.** A ruling, or a question only the owner can answer, is one line here and in no section's Now. The section's log keeps the record, `- MM-DD HH:MM -- RULED: the ruling -- "his words"`, with the same stamp as the line here.
- **Ruled is his words:** `MM-DD HH:MM -- the ruling -- "his words" -- plan`, added at the bottom, or above the first line with a later minute. If his words are only "yes" or "ok", quote the question too. His ideas and leans, and my picks, reads and verdicts, never stand under Ruled: they go under Open or a section's Shape so far, marked whose. An old line whose words cannot be found says (no words on file), and Open asks him "did you rule this?".
- **Open is what waits on the owner, and only that:** `the question (my pick: ...) -- owner -- plan`. His answer moves it to Ruled. Work for me or a test stays in its section. A review's list for him moves here when the review closes.
- **Short:** from Ruled to Other places, a line stays under 300 characters, and a Ruled or Open line ends with its plan number. A topic gets a section plan the turn it gets its first file, page or question; detail goes to the section's log. A Sections row carries no counts: a count lives once, in its section, with the command that made it.
- **Paths, not memory:** name every file by a path that resolves. After a move, rename, split or retirement, grep the old name over this design's plans the same turn and fix every undated line; dated lines stay as written. A section that grows a second topic (its own page or reports) is split; its dated record stays where it was written.
- **Living views:** every page, board, contents page and mock folder is one row: link, source path (somewhere a reboot cannot clear), date and version. That cell is the only place a version is written; elsewhere a view is named by title and link. When a ruling changes what a view shows, update the view and its cell the same turn. A page shows as ruled only what Ruled holds: a lean as his, a pick as mine. A new page gets a row here and on the contents page.
- **A mock folder is planted as you talk:** a named placeholder where each discussed piece would land, one line in its README, the same turn. One mock, changed in place: a clean machine with only the thing being built installed. An alternative is drawn inside it and marked open; a retired copy goes to the archive.
- **Memory entries** (`.trinity`) about a topic name its section plan. **A settled section** is closed and keeps its row, with what it concluded.

**Audit:** run the check at pick-up and before you stop; it prints each FAIL and a count. It cannot tell whether a line is still true, so at the end of each working day the design moved, read Open and Sections against the sections' Now, then add one line under Audits. When a fault gets past the check, change flow's template and its check, and say so in that line.

**Finished = closed.** Once every section is closed, whoever closed the last one closes the master, no permission asked: `drone @flow close {plan_number}`. Closing loses nothing: the registry keeps its row, @memory keeps the text, `drone @flow restore {plan_number}` reopens it. When several open plans orbit one question, any agent may close the lot and open ONE new plan for the live remainder, pointing back to the closed IDs.

---

## Ruled
<!-- MM-DD HH:MM -- the ruling -- "his words" -- plan. Oldest first: add at the bottom. -->

## Open
<!-- the question (my pick: ...) -- owner -- plan -->

## Sections

| Plan | Topic | Phase | Where it stands, in one line, no counts |
|------|-------|-------|------------------------------------------|

## Living views
<!-- The contents page first. Where: the link and the source path. Current as of: date and version only; what changed goes to the section's log. -->

| View | Where | Current as of | Section |
|------|-------|---------------|---------|

## Other places
<!-- What belongs to the whole design, one line each, no history: the original record, where his words are kept (session records), research folders, where closed plans are kept, reference repos, related plans. -->

## Audits
<!-- Check: bash ../flow/templates/dev_plans/master_check.sh . {plan_number}   (no FAIL line is a pass)
One line each: MM-DD HH:MM -- FAIL count before and after -- what was fixed -- what the method got wrong. Dated lines here stay as written. -->

---
*Created: {today}*

*Spoken summary: written only when the user asks for one, in plain sentences with no markup.*
