from __future__ import annotations

import os
from pathlib import Path

from command_runner import which
from exec_runner import run_tool, ContainerOptions
from tooling_info import collect_tool_versions
from error_types import BuildFailedError
from logging_utils import Logger
from models import ProjectAnalysis, BuildOptions, BuildResult, Language


class DotNetAdapter:
    name = ".net-single-file"

    def can_handle(self, analysis: ProjectAnalysis) -> bool:
        return Language.DOTNET in analysis.languages

    def build(self, analysis: ProjectAnalysis, options: BuildOptions, *, logger: Logger) -> BuildResult:
        project_root = analysis.root_dir
        out = options.output_path or (project_root / (project_root.name + (".exe" if os.name == "nt" else "")))
        out.parent.mkdir(parents=True, exist_ok=True)

        # Find a .csproj file
        csprojs = list(project_root.glob("**/*.csproj"))
        if not csprojs:
            raise BuildFailedError("No .csproj found for .NET build")
        csproj = csprojs[0]

        # dotnet publish -c Release /p:PublishSingleFile=true /p:IncludeAllContentForSelfExtract=true -o <dir>
        outdir = project_root / ".oryon" / "dotnet_out"
        outdir.mkdir(parents=True, exist_ok=True)
        args = [
            "dotnet",
            "publish",
            str(csproj),
            "-c",
            "Release",
            "/p:PublishSingleFile=true",
            "/p:IncludeAllContentForSelfExtract=true",
            "-o",
            str(outdir),
        ]
        # Optional trimming/self-contained via config
        if options.extra.get("dotnet_trim"):
            args.append("/p:PublishTrimmed=true")
            # warn: may break reflection-heavy apps; user-controlled
        if options.extra.get("dotnet_self_contained"):
            args.append("/p:SelfContained=true")
        if options.target:
            args.extend(["-r", options.target])
        co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
        run_tool(args, cwd=project_root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)

        # Find produced single file
        candidates = list(outdir.glob("*"))
        # Prefer files with executable extensions or no extension
        if not candidates:
            raise BuildFailedError("No output produced by dotnet publish")
        # Choose largest file as likely single-file bundle
        chosen = max(candidates, key=lambda p: p.stat().st_size)
        if out.exists():
            try:
                out.unlink()
            except OSError:
                pass
        chosen.replace(out)
        versions = collect_tool_versions([["dotnet", "--version"]], cwd=project_root, timeout=options.timeout_seconds, container=co, logger=logger)
        return BuildResult(output_file=out, adapter_name=self.name, tool_versions=versions)
