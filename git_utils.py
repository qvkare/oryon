from __future__ import annotations

import hashlib
import os
import re
import shutil
import tempfile
from dataclasses import dataclass
from pathlib import Path

from command_runner import run_command, which
from error_types import InvalidInputError
from logging_utils import Logger


GIT_URL_RE = re.compile(r"^(git@|https?://|ssh://).*")


@dataclass
class RepoCheckout:
    path: Path
    should_cleanup: bool


def is_git_url(s: str) -> bool:
    return bool(GIT_URL_RE.match(s)) or s.endswith(".git")


def checkout_repo(url: str, *, base_tmp: Path, logger: Logger) -> RepoCheckout:
    if which("git") is None:
        raise InvalidInputError("git tool not found in PATH, cannot clone repository URL")
    base_tmp.mkdir(parents=True, exist_ok=True)
    h = hashlib.sha256(url.encode("utf-8")).hexdigest()[:12]
    dest = base_tmp / f"repo_{h}"
    if dest.exists():
        shutil.rmtree(dest, ignore_errors=True)
    run_command(["git", "clone", "--depth", "1", url, str(dest)], cwd=base_tmp, timeout=600, env=os.environ.copy(), logger=logger)
    return RepoCheckout(path=dest, should_cleanup=True)


def repo_info(path: Path, logger: Logger) -> dict:
    info = {}
    if which("git") is None:
        return info
    try:
        r1 = run_command(["git", "rev-parse", "HEAD"], cwd=path, timeout=10, env=os.environ.copy(), logger=logger)
        info["commit"] = r1.stdout.strip()
    except Exception:
        pass
    try:
        r2 = run_command(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=path, timeout=10, env=os.environ.copy(), logger=logger)
        info["branch"] = r2.stdout.strip()
    except Exception:
        pass
    try:
        r3 = run_command(["git", "config", "--get", "remote.origin.url"], cwd=path, timeout=10, env=os.environ.copy(), logger=logger)
        info["remote"] = r3.stdout.strip()
    except Exception:
        pass
    return info
