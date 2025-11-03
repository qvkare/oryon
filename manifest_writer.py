from __future__ import annotations

import json
import platform
import time
from pathlib import Path
import hashlib

from logging_utils import Logger
from models import ProjectAnalysis, BuildOptions, BuildResult
from git_utils import repo_info


def write_manifest(analysis: ProjectAnalysis, result: BuildResult | list[BuildResult], options: BuildOptions, *, logger: Logger) -> None:
    if not options.manifest_out:
        return
    def serialize_result(r: BuildResult):
        return {
            "adapter": r.adapter_name,
            "output": str(r.output_file),
            "tools": r.tool_versions,
        }

    results = [result] if isinstance(result, BuildResult) else result
    # Hash outputs
    outputs = []
    for r in results:
        try:
            p = Path(r.output_file)
            h = hashlib.sha256()
            with open(p, 'rb') as f:
                for chunk in iter(lambda: f.read(1024 * 1024), b''):
                    h.update(chunk)
            outputs.append({
                "path": str(p),
                "size": p.stat().st_size,
                "sha256": h.hexdigest(),
                "adapter": r.adapter_name,
                "tools": r.tool_versions,
            })
        except Exception:
            outputs.append({
                "path": str(r.output_file),
                "adapter": r.adapter_name,
                "tools": r.tool_versions,
            })

    data = {
        "timestamp": int(time.time()),
        "system": {
            "platform": platform.system(),
            "release": platform.release(),
            "python": platform.python_version(),
        },
        "project": {
            "root": str(analysis.root_dir),
            "languages": [l.value for l in analysis.languages],
            "files": len(analysis.files),
            "git": repo_info(analysis.root_dir, logger),
        },
        "build": {
            "artifacts": outputs,
            "target": options.target,
            "platform": options.platform,
            "arch": options.arch,
            "containerized": bool(options.containerize),
            "container_engine": options.container_engine,
            "container_image": options.container_image,
            "network": options.container_network,
            "timeout": options.timeout_seconds,
        },
    }
    out = options.manifest_out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, indent=2), encoding="utf-8")
    logger.info(f"Manifest written to {out}")
