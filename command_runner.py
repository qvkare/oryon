from __future__ import annotations

import os
import shlex
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence, Optional

from error_types import BuildFailedError, ToolNotFoundError
from logging_utils import Logger


@dataclass
class CommandResult:
    returncode: int
    stdout: str
    stderr: str


def which(cmd: str) -> Optional[str]:
    for path in os.environ.get("PATH", "").split(os.pathsep):
        full = Path(path) / cmd
        if os.name == "nt":
            candidates = [full, full.with_suffix(".exe"), full.with_suffix(".cmd"), full.with_suffix(".bat")]
        else:
            candidates = [full]
        for c in candidates:
            if c.exists() and os.access(c, os.X_OK):
                return str(c)
    return None


def run_command(args: Sequence[str], *, cwd: Path | None, timeout: int, env: dict[str, str] | None, logger: Logger) -> CommandResult:
    if not args:
        raise ValueError("args must not be empty")

    exe = args[0]
    if which(exe) is None:
        raise ToolNotFoundError(f"Required tool not found in PATH: {exe}")

    cmd_str = " ".join(shlex.quote(a) for a in args)
    logger.info(f"$ {cmd_str}")
    try:
        proc = subprocess.run(
            args,
            cwd=str(cwd) if cwd else None,
            env=env,
            timeout=timeout,
            capture_output=True,
            text=True,
            check=False,
        )
    except subprocess.TimeoutExpired as e:
        raise BuildFailedError(f"Command timed out after {timeout}s: {cmd_str}") from e

    if proc.returncode != 0:
        raise BuildFailedError(f"Command failed ({proc.returncode}): {cmd_str}\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}")

    return CommandResult(returncode=proc.returncode, stdout=proc.stdout, stderr=proc.stderr)
