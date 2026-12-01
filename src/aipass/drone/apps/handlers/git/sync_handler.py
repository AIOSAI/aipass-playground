# =================== AIPass ====================
# Name: sync_handler.py
# Description: Safe main branch synchronization
# Version: 1.2.0
# Created: 2026-03-17
# Modified: 2026-11-29
# =============================================

"""
Branch synchronization — works on both main and dev.

On main: pulls latest from origin/main.
On dev: when origin/dev is ahead (a PR merged into dev outside drone), rebases the unpushed
         local commits onto origin/dev first; a conflict aborts and leaves dev as it was.
         Then fast-forwards dev to origin/main; refuses if dev has diverged — no silent rewrite.
From other branch: checks out main first, then pulls.
"""

from __future__ import annotations

import subprocess

from aipass.prax import logger
from aipass.drone.apps.handlers.json import json_handler
from aipass.drone.apps.handlers.git.lock_handler import find_repo_root

# fix and smart-sync act on main only; merge-main is the door that brings origin/main into dev.
DIVERGED_FROM_MAIN = "Dev has diverged from main — cannot fast-forward. Use 'drone @git merge-main' to merge it in."


def stash_changes(repo_root) -> tuple[bool, str]:
    """Run ``git stash``; returns (stashed, error). A failed stash stashed nothing, so no later pop may run."""
    stash = subprocess.run(["git", "stash"], capture_output=True, text=True, cwd=str(repo_root))
    if stash.returncode != 0:
        return False, f"git stash failed: {stash.stderr.strip()}"
    return "No local changes to save" not in stash.stdout, ""


def sync_main(autostash: bool = False) -> dict:
    """Sync current branch with origin/main. On dev: fast-forward (no checkout). On main/other: pull."""
    repo_root = find_repo_root()
    stashed = False

    try:
        head = subprocess.run(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            capture_output=True,
            text=True,
            cwd=str(repo_root),
        )
        current_branch = head.stdout.strip() if head.returncode == 0 else ""

        if current_branch == "dev":
            return _sync_dev(repo_root, autostash)

        if current_branch != "main":
            checkout = subprocess.run(
                ["git", "checkout", "main"],
                capture_output=True,
                text=True,
                cwd=str(repo_root),
            )
            if checkout.returncode != 0:
                msg = f"Failed to checkout main: {checkout.stderr.strip()}"
                logger.error(msg)
                return {"success": False, "message": msg, "stdout": checkout.stdout}

        if autostash:
            stashed, error = stash_changes(repo_root)
            if error:
                logger.error(error)
                return {"success": False, "message": error, "stdout": ""}

        fetch = subprocess.run(
            ["git", "fetch", "origin"],
            capture_output=True,
            text=True,
            cwd=str(repo_root),
        )
        if fetch.returncode != 0:
            msg = f"Failed to fetch: {fetch.stderr.strip()}"
            logger.error(msg)
            if stashed:
                subprocess.run(
                    ["git", "stash", "pop"],
                    capture_output=True,
                    text=True,
                    cwd=str(repo_root),
                )
            return {"success": False, "message": msg, "stdout": ""}

        rev_list = subprocess.run(
            ["git", "rev-list", "--left-right", "--count", "main...origin/main"],
            capture_output=True,
            text=True,
            cwd=str(repo_root),
        )
        ahead, behind = 0, 0
        if rev_list.returncode == 0:
            parts = rev_list.stdout.strip().split()
            ahead = int(parts[0]) if len(parts) >= 1 else 0
            behind = int(parts[1]) if len(parts) >= 2 else 0

        if ahead > 0 and behind > 0:
            # Diverged: merge, so local commits are never rewritten.
            result = subprocess.run(
                ["git", "merge", "origin/main", "--no-edit"],
                capture_output=True,
                text=True,
                cwd=str(repo_root),
            )
            if result.returncode != 0:
                msg = f"Merge conflict (ahead={ahead}, behind={behind}): {result.stderr.strip()}"
                logger.error(msg)
                if stashed:
                    subprocess.run(
                        ["git", "stash", "pop"],
                        capture_output=True,
                        text=True,
                        cwd=str(repo_root),
                    )
                return {"success": False, "message": msg, "stdout": result.stdout}
            stdout = result.stdout.strip()
            msg = f"Synced main via merge (was ahead={ahead}, behind={behind}): {stdout}"
        else:
            result = subprocess.run(
                ["git", "pull", "--rebase"],
                capture_output=True,
                text=True,
                cwd=str(repo_root),
            )
            if result.returncode != 0:
                raw = result.stderr.strip()
                msg = f"Failed to pull: {raw}"
                if not autostash and ("unstaged changes" in raw or "uncommitted changes" in raw):
                    msg += "\n  Tip: retry with 'drone @git sync --autostash' to stash local changes first"
                logger.error(msg)
                if stashed:
                    subprocess.run(
                        ["git", "stash", "pop"],
                        capture_output=True,
                        text=True,
                        cwd=str(repo_root),
                    )
                return {"success": False, "message": msg, "stdout": result.stdout}
            stdout = result.stdout.strip()
            msg = f"Synced main: {stdout}"

        if stashed:
            pop = subprocess.run(
                ["git", "stash", "pop"],
                capture_output=True,
                text=True,
                cwd=str(repo_root),
            )
            if pop.returncode != 0:
                msg = f"{msg}\nStash pop failed — your changes are kept in stash@{{0}}: {pop.stderr.strip()}"
                logger.error(msg)
                return {"success": False, "message": msg, "stdout": stdout}

        json_handler.log_operation(
            "sync_main",
            {"result": stdout, "ahead": ahead, "behind": behind, "autostash": autostash},
        )
        logger.info(msg)
        return {"success": True, "message": msg, "stdout": stdout}

    except (OSError, subprocess.SubprocessError) as exc:
        msg = f"Sync failed: {exc}"
        logger.error(msg)
        return {"success": False, "message": msg, "stdout": ""}


def _git(repo_root, *argv: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *argv], capture_output=True, text=True, cwd=str(repo_root))


def _behind_origin_dev(repo_root) -> tuple[int, str]:
    """Commits on origin/dev that local dev lacks; (0, "") when origin has no dev, (0, error) when unreadable."""
    count = _git(repo_root, "rev-list", "--count", "HEAD..origin/dev")
    if count.returncode == 0:
        return int(count.stdout.strip() or 0), ""
    if "unknown revision" in count.stderr:
        logger.info("sync_dev: origin has no dev branch, nothing to realign onto")
        return 0, ""
    return 0, f"Cannot compare dev with origin/dev: {count.stderr.strip()}"


def _realign_dev(repo_root, behind: int) -> dict:
    """Replay dev's unpushed commits onto origin/dev; a failed rebase is aborted, so dev is left as it was."""
    # --rebase-merges: an unpushed merge-main commit must stay a merge, not be flattened into dev.
    rebase = _git(repo_root, "rebase", "--rebase-merges", "origin/dev")
    if rebase.returncode == 0:
        msg = f"Realigned dev onto origin/dev: {behind} commit(s) taken in, unpushed local commits replayed on top."
        json_handler.log_operation("sync_dev_realign", {"behind": behind})
        logger.info(msg)
        return {"success": True, "message": msg, "stdout": rebase.stdout.strip()}
    conflicted = _git(repo_root, "diff", "--name-only", "--diff-filter=U").stdout.split()
    abort = _git(repo_root, "rebase", "--abort")
    msg = (
        f"Dev was not realigned onto origin/dev ({behind} commit(s) behind): the rebase failed"
        + (f", conflicts in: {', '.join(conflicted)}" if conflicted else f": {rebase.stderr.strip()}")
        + (
            ". The rebase is aborted and dev is as it was."
            if abort.returncode == 0
            else f". git rebase --abort also failed, a rebase is in progress: {abort.stderr.strip()}"
        )
    )
    logger.error(msg)
    return {"success": False, "message": msg, "stdout": rebase.stdout}


def realign_dev(repo_root) -> dict:
    """Fetch, then rebase dev's unpushed commits onto origin/dev when it is ahead; merge's dev-base step.

    The caller is on dev with a clean tree; a conflict is aborted by ``_realign_dev`` and dev is left as it was.
    """
    fetch = _git(repo_root, "fetch", "origin", "--prune")
    if fetch.returncode != 0:
        msg = f"Fetch failed: {fetch.stderr.strip()}"
        logger.error(msg)
        return {"success": False, "message": msg, "stdout": ""}
    behind, error = _behind_origin_dev(repo_root)
    if error:
        logger.error(error)
        return {"success": False, "message": error, "stdout": ""}
    if not behind:
        return {"success": True, "message": "Dev is even with origin/dev.", "stdout": ""}
    return _realign_dev(repo_root, behind)


def _sync_dev(repo_root, autostash: bool = False) -> dict:
    """Realign dev onto origin/dev when it is behind, then fast-forward dev to origin/main.

    A PR merged into dev outside drone leaves origin/dev ahead; only unpushed local commits are rebased,
    never a push, force or reset. The main step is ``--ff-only``: merges to main are merge-commits.
    """
    fetch = _git(repo_root, "fetch", "origin", "--prune")
    if fetch.returncode != 0:
        return {"success": False, "message": f"Fetch failed: {fetch.stderr.strip()}", "stdout": ""}

    behind, error = _behind_origin_dev(repo_root)
    if error:
        logger.error(error)
        return {"success": False, "message": error, "stdout": ""}

    stashed = False
    # A rebase refuses a dirty tree, so a realign stashes with or without --autostash.
    if autostash or behind:
        stashed, error = stash_changes(repo_root)
        if error:
            logger.error(error)
            return {"success": False, "message": error, "stdout": ""}

    realigned = ""
    if behind:
        realign = _realign_dev(repo_root, behind)
        if not realign["success"]:
            if stashed:
                _git(repo_root, "stash", "pop")
            return realign
        realigned = realign["message"] + "\n"

    result = _git(repo_root, "merge", "--ff-only", "origin/main")

    if stashed:
        pop = _git(repo_root, "stash", "pop")
        if pop.returncode != 0:
            msg = f"{realigned}Stash pop failed — your changes are kept in stash@{{0}}: {pop.stderr.strip()}"
            logger.error(msg)
            return {"success": False, "message": msg, "stdout": result.stdout}

    if result.returncode != 0:
        raw = result.stderr.strip()
        if "fast-forward" in raw.lower():
            msg = f"{realigned}{DIVERGED_FROM_MAIN}"
        else:
            msg = f"{realigned}Failed to sync dev from main: {raw}"
        logger.error(msg)
        return {"success": False, "message": msg, "stdout": result.stdout}

    stdout = result.stdout.strip()
    msg = f"{realigned}Synced dev from origin/main (fast-forward): {stdout}"
    json_handler.log_operation("sync_dev", {"result": stdout, "autostash": autostash, "realigned": behind})
    logger.info(msg)
    return {"success": True, "message": msg, "stdout": stdout}


def sync_main_ref() -> dict:
    """Update local main ref to match origin without checkout.

    Fails if local main has commits not on origin (non-fast-forward).
    """
    repo_root = find_repo_root()
    try:
        result = subprocess.run(
            ["git", "fetch", "origin", "main:main"],
            capture_output=True,
            text=True,
            cwd=str(repo_root),
        )
        if result.returncode != 0:
            msg = f"Cannot update local main ref: {result.stderr.strip()}"
            logger.error(msg)
            return {"success": False, "message": msg, "stdout": ""}

        stdout = result.stdout.strip()
        msg = f"Updated local main ref: {stdout or 'up to date'}"
        json_handler.log_operation("sync_main_ref", {"result": stdout})
        logger.info(msg)
        return {"success": True, "message": msg, "stdout": stdout}
    except (OSError, subprocess.SubprocessError) as exc:
        msg = f"sync_main_ref failed: {exc}"
        logger.error(msg)
        return {"success": False, "message": msg, "stdout": ""}
