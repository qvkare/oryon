from __future__ import annotations

import io
import os
from pathlib import Path
from typing import Iterable, Iterator

from models import IgnoreRules


DEFAULT_EXCLUDED_DIRS = {
    ".git",
    ".hg",
    ".svn",
    "node_modules",
    "dist",
    "build",
    "out",
    "target",
    "vendor",
    "__pycache__",
    ".mypy_cache",
    ".pytest_cache",
    ".idea",
    ".vscode",
    ".venv",
    "venv",
    ".terraform",
}

DEFAULT_EXCLUDED_FILE_GLOBS = [
    "*.min.js",
    "*.map",
    "*.lock",
    "*.log",
    "*.bin",
    "*.obj",
    "*.class",
    "*.dll",
    "*.so",
    "*.dylib",
    "*.zip",
    "*.tar",
    "*.gz",
    "*.7z",
    "*.png",
    "*.jpg",
    "*.jpeg",
    "*.gif",
    "*.svg",
    "*.pdf",
    "*.ttf",
    "*.otf",
]

DEFAULT_SECRET_FILES = [
    ".env",
    ".env.*",
    "*.pem",
    "*.key",
    "id_rsa",
    "id_dsa",
    "*.p12",
    "*.pfx",
    "*secret*",
    "*secrets*",
    "*credential*",
    "*credentials*",
    "*.keystore",
]


def is_binary_data(chunk: bytes) -> bool:
    if not chunk:
        return False
    # Heuristic: presence of NUL byte or high non-text ratio
    if b"\x00" in chunk:
        return True
    text_chars = bytearray({7, 8, 9, 10, 12, 13, 27} | set(range(0x20, 0x100)))
    nontext = chunk.translate(None, text_chars)
    return float(len(nontext)) / float(len(chunk)) > 0.30


def read_small_text(path: Path, max_bytes: int = 64 * 1024) -> str:
    with open(path, "rb") as f:
        data = f.read(max_bytes)
        if is_binary_data(data):
            return ""
        # try utf-8 first then fallback
        try:
            return data.decode("utf-8", errors="replace")
        except Exception:
            return data.decode("latin-1", errors="replace")


def iter_project_files(root: Path, ignore: IgnoreRules) -> Iterator[Path]:
    root = root.resolve()
    for dirpath, dirnames, filenames in os.walk(root):
        d = Path(dirpath)
        rel_dir = d.relative_to(root)

        # mutate dirnames in-place to prune traversal
        pruned = []
        for name in list(dirnames):
            if name.lower() in set(ignore.excluded_dirs):
                pruned.append(name)
        for name in pruned:
            dirnames.remove(name)

        for fname in filenames:
            p = d / fname
            # Avoid following symlinks to prevent escape outside root
            try:
                if p.is_symlink():
                    continue
            except OSError:
                continue
            rel = p.relative_to(root)
            if should_exclude(rel.as_posix(), ignore):
                continue
            yield p


def should_exclude(rel_path_posix: str, ignore: IgnoreRules) -> bool:
    from fnmatch import fnmatch

    # Force-include overrides anything
    for pat in ignore.included_file_globs:
        if fnmatch(rel_path_posix, pat):
            return False

    # Fast secret file path check
    for pat in DEFAULT_SECRET_FILES:
        if fnmatch(rel_path_posix, pat):
            return True

    for pat in ignore.excluded_file_globs:
        if fnmatch(rel_path_posix, pat):
            return True

    for pat in ignore.patterns:
        if not pat or pat.startswith("#"):
            continue
        # treat patterns ending with / as directory patterns
        if pat.endswith("/"):
            if rel_path_posix.startswith(pat[:-1]):
                return True
        else:
            if fnmatch(rel_path_posix, pat):
                return True
    return False
