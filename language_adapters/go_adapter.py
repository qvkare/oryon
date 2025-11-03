from __future__ import annotations

import os
from pathlib import Path

from command_runner import which
from exec_runner import run_tool, ContainerOptions
from tooling_info import collect_tool_versions
from error_types import BuildFailedError
from logging_utils import Logger
from models import ProjectAnalysis, BuildOptions, BuildResult, Language


class GoAdapter:
    name = "go-build"

    def can_handle(self, analysis: ProjectAnalysis) -> bool:
        return Language.GO in analysis.languages

    def build(self, analysis: ProjectAnalysis, options: BuildOptions, *, logger: Logger) -> BuildResult:
        project_root = analysis.root_dir
        out = options.output_path or (project_root / (project_root.name))
        out.parent.mkdir(parents=True, exist_ok=True)

        args = ["go", "build", "-o", str(out)]
        co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
        run_tool(args, cwd=project_root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)

        if not out.exists():
            raise BuildFailedError("go build reported success but output file was not found")
        versions = collect_tool_versions([["go", "version"]], cwd=project_root, timeout=options.timeout_seconds, container=co, logger=logger)
        return BuildResult(output_file=out, adapter_name=self.name, tool_versions=versions)
