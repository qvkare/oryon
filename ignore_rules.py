from __future__ import annotations

from pathlib import Path
from typing import List

from logging_utils import Logger
from models import IgnoreRules
from fs_utils import DEFAULT_EXCLUDED_DIRS, DEFAULT_EXCLUDED_FILE_GLOBS


DEFAULT_GITIGNORE_LIKE = [
    "# Default Oryon excludes",
    "*.pyc",
    "*.pyo",
    "*.pyd",
    "*.swp",
    "*.swo",
    "*.tmp",
    "*.bak",
    "*.old",
    "coverage/",
]


def _read_lines(path: Path) -> List[str]:
    try:
        return path.read_text(encoding="utf-8", errors="ignore").splitlines()
    except Exception:
        return []


def load_ignore_rules(project_input: str, *, extra_file: str | None, extra_patterns: List[str] | None, logger: Logger, include_patterns: List[str] | None = None) -> IgnoreRules:
    # If a Git URL is given, ignore rules will be set after clone; for now assume path
    root = Path(project_input).resolve()
    patterns: List[str] = []

    gitignore = root / ".gitignore"
    secignore = root / ".secignore"
    oryonignore = root / ".oryonignore"
    bundleignore = root / ".bundleignore"
    if gitignore.exists():
        logger.debug("Loading .gitignore")
        patterns.extend(_read_lines(gitignore))
    if secignore.exists():
        logger.debug("Loading .secignore")
        patterns.extend(_read_lines(secignore))
    if oryonignore.exists():
        logger.debug("Loading .oryonignore")
        patterns.extend(_read_lines(oryonignore))
    if bundleignore.exists():
        logger.debug("Loading .bundleignore")
        patterns.extend(_read_lines(bundleignore))

    patterns.extend(DEFAULT_GITIGNORE_LIKE)

    if extra_file:
        p = Path(extra_file)
        if p.exists():
            logger.debug(f"Loading extra exclude file: {p}")
            patterns.extend(_read_lines(p))
        else:
            logger.warn(f"Exclude file not found: {p}")

    if extra_patterns:
        patterns.extend([p for p in extra_patterns if p])

    return IgnoreRules(
        root_dir=root,
        patterns=patterns,
        excluded_dirs=list(sorted(DEFAULT_EXCLUDED_DIRS)),
        excluded_file_globs=list(sorted(DEFAULT_EXCLUDED_FILE_GLOBS)),
        included_file_globs=[p for p in (include_patterns or []) if p],
    )
