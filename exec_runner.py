from __future__ import annotations

import os
import shlex
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

from command_runner import run_command, CommandResult, which
from error_types import BuildFailedError
from logging_utils import Logger


@dataclass
class ContainerOptions:
    enabled: bool = False
    engine: str = "docker"  # docker|podman
    image: str | None = None
    network: str = "none"  # none|bridge|host


def _sanitize_env(env: dict[str, str]) -> dict[str, str]:
    keep = {"PATH", "HOME", "USER", "SHELL", "TMP", "TEMP"}
    deny_keys = [
        "TOKEN",
        "SECRET",
        "PASSWORD",
        "AWS_",
        "GITHUB",
        "AZURE",
        "GOOGLE",
        "GCLOUD",
        "DOCKER_",
        "KUBE",
        "SSH_",
    ]
    out = {}
    for k, v in env.items():
        if k in keep:
            out[k] = v
            continue
        up = k.upper()
        if any(up.startswith(prefix) or (prefix in up) for prefix in deny_keys):
            continue
        # default: drop
    return out


def run_tool(args: Sequence[str], *, cwd: Path | None, timeout: int, env: dict[str, str] | None, logger: Logger, container: ContainerOptions | None = None, sanitize_env: bool = True) -> CommandResult:
    base_env = env if env is not None else os.environ.copy()
    env_used = _sanitize_env(base_env) if sanitize_env else base_env
    if not container or not container.enabled:
        return run_command(args, cwd=cwd, timeout=timeout, env=env_used, logger=logger)

    if not container.image:
        raise BuildFailedError("Container mode enabled but no --container-image provided")

    engine = container.engine or "docker"
    if which(engine) is None:
        raise BuildFailedError(f"Container engine '{engine}' not found in PATH")

    workdir = cwd or Path.cwd()
    # Map workspace into /workspace
    bind_src = str(workdir.resolve())
    bind_dst = "/workspace"
    # Compose container command
    network_args: list[str] = []
    if container.network:
        if engine == "docker":
            network_args = ["--network", container.network]
        elif engine == "podman":
            # podman uses same flag name
            network_args = ["--network", container.network]

    tool_cmd = " ".join(shlex.quote(a) for a in args)
    inner = ["/bin/sh", "-lc", tool_cmd]
    cargs = [engine, "run", "--rm", "-t"] + network_args + [
        "-v",
        f"{bind_src}:{bind_dst}",
        "-w",
        bind_dst,
        container.image,
    ] + inner

    # Minimal environment (inherit only safe subset)
    env2 = env_used
    return run_command(cargs, cwd=workdir, timeout=timeout, env=env2, logger=logger)
