from __future__ import annotations

from pathlib import Path
from typing import Dict, Iterable, List

from exec_runner import run_tool, ContainerOptions
from logging_utils import Logger


def collect_tool_versions(commands: List[List[str]], *, cwd: Path, timeout: int, container: ContainerOptions, logger: Logger) -> Dict[str, str]:
    versions: Dict[str, str] = {}
    for cmd in commands:
        try:
            res = run_tool(cmd, cwd=cwd, timeout=timeout, env=None, logger=logger, container=container)
            out = (res.stdout or res.stderr or "").strip().splitlines()
            ver_line = out[0] if out else ""
            versions[cmd[0]] = ver_line
        except Exception:
            # Ignore on failure; do best-effort collection
            continue
    return versions

