# =================== AIPass ====================
# Name: repo_create_handler.py
# Description: repo create | archive: a new PRIVATE GitHub repository, or one made read-only; admin seat, recorded
# Version: 1.1.0
# Created: 2026-12-09
# Modified: 2026-12-11
# =============================================

"""``drone @git repo create <OWNER>/<NAME> [--gitignore <template>] | repo archive <OWNER>/<NAME>``.

create: private is not a default here, it is the only shape: ``--private`` is always sent, and any
flag but ``--gitignore`` is refused, so no argument reaches gh that could make a public one.
archive: GitHub's own archive, read-only; un-archiving is the owner's, in GitHub's settings.
The door's seat rule (the verified admin rail) and record (``git_repo_door.jsonl``) apply, though
no local repository is involved. Never deletes, renames, transfers or changes visibility.
"""

from __future__ import annotations

import re

from aipass.drone.apps.handlers.git import gh_chores, repo_door
from aipass.drone.apps.handlers.git.gh_chores import ChoreRefusal
from aipass.drone.apps.handlers.json import json_handler

VERB = "repo create"
ARCHIVE_VERB = "repo archive"
# GitHub's own limits: an owner is 1-39 letters, digits or inner hyphens; a name 1-100 of [A-Za-z0-9._-].
_SLUG = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?/[A-Za-z0-9._-]{1,100}")

USAGE = (
    "Usage: drone @git repo create <OWNER>/<NAME> [--gitignore <template>]  (private repositories only)"
    " | repo archive <OWNER>/<NAME>"
)
REFUSE_SUB = (
    "'repo {sub}' is not served. repo serves create (a new private repository) and archive (one made read-only) only."
)
REFUSE_NAME = "{verb} needs one OWNER/NAME, such as AIOSAI/aipass-terminal; '{name}' is not one."
REFUSE_TEMPLATE = "repo create --gitignore takes a template name, such as Python; '{template}' is not one."
REFUSE_EXISTS = "repo create refused: github.com/{slug} already exists. Nothing was changed."
REFUSE_NOT_THERE = (
    "repo archive refused: github.com/{slug} does not exist, or this sign-in cannot see it. Nothing was changed."
)
CREATED = "Created private repository https://github.com/{slug}{shape}"
SHAPE_IGNORE = " with GitHub's {template} .gitignore as its first commit."
SHAPE_EMPTY = ", empty: no commit, no README, no licence."
ARCHIVED = (
    "Archived https://github.com/{slug}: it is read-only now. "
    "The owner un-archives it in the repository's settings on GitHub."
)
ALREADY_ARCHIVED = "https://github.com/{slug} is archived already. Nothing was changed."


def _slug(names: list[str], verb: str) -> str:
    """The one OWNER/NAME named, or raise ChoreRefusal."""
    if len(names) != 1 or not _SLUG.fullmatch(names[0]) or names[0].split("/")[1] in (".", ".."):
        raise ChoreRefusal(REFUSE_NAME.format(verb=verb, name=" ".join(names)))
    return names[0]


def _create(args: list[str]) -> tuple[str, str]:
    """Check, then create; return ``(slug, answer)`` or raise ChoreRefusal."""
    names, values = gh_chores.parse_flags(args, ("--gitignore",), VERB)
    slug = _slug(names, VERB)
    template = values.get("--gitignore")
    if template is not None and (not template.strip() or template.startswith("-")):
        raise ChoreRefusal(REFUSE_TEMPLATE.format(template=template))
    try:
        gh_chores.gh(["api", f"repos/{slug}", "--jq", ".full_name"], verb=VERB, slug=slug)
    except ChoreRefusal as refusal:
        if not gh_chores.is_not_found(refusal):
            raise
    else:
        raise ChoreRefusal(REFUSE_EXISTS.format(slug=slug))
    # --gitignore=<T> in one token: a value can never be read by gh as a flag of its own.
    argv = ["repo", "create", slug, "--private"] + ([f"--gitignore={template}"] if template else [])
    gh_chores.gh(argv, verb=VERB, slug=slug)
    json_handler.log_operation("git_repo_create", {"github": slug, "gitignore": template or ""})
    shape = SHAPE_IGNORE.format(template=template) if template else SHAPE_EMPTY
    return slug, CREATED.format(slug=slug, shape=shape)


def _archive(args: list[str]) -> tuple[str, str]:
    """Read the repository's state, then archive it unless it is already; return ``(slug, answer)``."""
    names, _ = gh_chores.parse_flags(args, (), ARCHIVE_VERB)
    slug = _slug(names, ARCHIVE_VERB)
    try:
        archived = gh_chores.gh(["api", f"repos/{slug}", "--jq", ".archived"], verb=ARCHIVE_VERB, slug=slug)
    except ChoreRefusal as refusal:
        if gh_chores.is_not_found(refusal):
            raise ChoreRefusal(REFUSE_NOT_THERE.format(slug=slug)) from refusal
        raise
    if archived.strip() == "true":
        return slug, ALREADY_ARCHIVED.format(slug=slug)
    gh_chores.gh(["repo", "archive", slug, "--yes"], verb=ARCHIVE_VERB, slug=slug)
    json_handler.log_operation("git_repo_archive", {"github": slug})
    return slug, ARCHIVED.format(slug=slug)


def repo_command(args: list[str]) -> dict:
    """``repo create | archive``, as a routing result: WHO first, then the name, then GitHub; one door record."""
    verdict = repo_door.admin_verdict()
    verb = f"repo {args[0]}" if args else "repo"
    requested = args[1] if len(args) > 1 else ""
    try:
        if not verdict.granted:
            raise ChoreRefusal(verdict.refusal)
        if not args or args[0] not in ("create", "archive"):
            raise ChoreRefusal(REFUSE_SUB.format(sub=args[0]) if args else USAGE)
        requested, text = (_create if args[0] == "create" else _archive)(args[1:])
        answer = gh_chores.answer(text)
    except ChoreRefusal as refusal:
        answer = gh_chores.answer(str(refusal), exit_code=1)
    repo_door.record_use(
        caller=verdict.caller,
        verb=verb,
        args=args,
        requested=requested,
        repo=requested,
        head_before="",
        head_after="",
        exit_code=answer["exit_code"],
        outcome=repo_door.OUTCOME_RAN if answer["exit_code"] == 0 else repo_door.OUTCOME_REFUSED,
        reason=answer["stderr"],
    )
    return answer
