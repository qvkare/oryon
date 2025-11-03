from __future__ import annotations

import shutil
from pathlib import Path

from logging_utils import Logger


def remove_oryon_dirs(root: Path, *, deep: bool, logger: Logger) -> None:
    base = root / ".oryon"
    if not base.exists():
        return
    targets = [
        base / "tmp",
        base / "cache.json",
        base / "artifacts",
        base / "cmake_build",
        base / "dotnet_out",
    ]
    if deep:
        targets.append(base)
    for t in targets:
        try:
            if t.is_dir():
                shutil.rmtree(t, ignore_errors=True)
            elif t.exists():
                t.unlink()
        except Exception:
            pass

