# =================== AIPass ====================
# Name: repo_create_handler.py
# Description: repo create: a new PRIVATE GitHub repository through gh, admin seat only, recorded
# Version: 1.0.0
# Created: 2026-12-09
# Modified: 2026-12-09
# =============================================

"""``drone @git repo create <OWNER>/<NAME> [--gitignore <template>]``: a new private GitHub repository.

Private is not a default here, it is the only shape: ``--private`` is always sent, and any flag
but ``--gitignore`` is refused, so no argument reaches gh that could make a public one. The door's
seat rule (the verified admin rail) and record (``git_repo_door.jsonl``) apply, though no local
repository is involved. Never deletes, renames, transfers or changes visibility.
"""

from __future__ import annotations

import re

from aipass.drone.apps.handlers.git import gh_chores, repo_door
from aipass.drone.apps.handlers.git.gh_chores import ChoreRefusal
from aipass.drone.apps.handlers.json import json_handler

VERB = "repo create"
# GitHub's own limits: an owner is 1-39 letters, digits or inner hyphens; a name 1-100 of [A-Za-z0-9._-].
_SLUG = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?/[A-Za-z0-9._-]{1,100}")

USAGE = "Usage: drone @git repo create <OWNER>/<NAME> [--gitignore <template>]  (private repositories only)"
REFUSE_SUB = "'repo {sub}' is not served. repo serves create only: a new private repository."
REFUSE_NAME = "repo create needs one OWNER/NAME, such as AIOSAI/aipass-terminal; '{name}' is not one."
REFUSE_TEMPLATE = "repo create --gitignore takes a template name, such as Python; '{template}' is not one."
REFUSE_EXISTS = "repo create refused: github.com/{slug} already exists. Nothing was changed."
CREATED = "Created private repository https://github.com/{slug}{shape}"
SHAPE_IGNORE = " with GitHub's {template} .gitignore as its first commit."
SHAPE_EMPTY = ", empty: no commit, no README, no licence."


def _create(args: list[str]) -> tuple[str, str]:
    """Check, then create; return ``(slug, answer)`` or raise ChoreRefusal."""
    if not args or args[0] != "create":
        raise ChoreRefusal(REFUSE_SUB.format(sub=args[0]) if args else USAGE)
    names, values = gh_chores.parse_flags(args[1:], ("--gitignore",), VERB)
    if len(names) != 1 or not _SLUG.fullmatch(names[0]) or names[0].split("/")[1] in (".", ".."):
        raise ChoreRefusal(REFUSE_NAME.format(name=" ".join(names)))
    slug = names[0]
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


def repo_command(args: list[str]) -> dict:
    """``repo create``, as a routing result: WHO first, then the name, then GitHub; one door record either way."""
    verdict = repo_door.admin_verdict()
    requested = args[1] if len(args) > 1 else ""
    try:
        if not verdict.granted:
            raise ChoreRefusal(verdict.refusal)
        requested, text = _create(args)
        answer = gh_chores.answer(text)
    except ChoreRefusal as refusal:
        answer = gh_chores.answer(str(refusal), exit_code=1)
    repo_door.record_use(
        caller=verdict.caller,
        verb=VERB,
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
