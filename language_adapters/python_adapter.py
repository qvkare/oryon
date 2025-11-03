from __future__ import annotations

import os
from pathlib import Path
from typing import Optional

from command_runner import which
from exec_runner import run_tool, ContainerOptions
from tooling_info import collect_tool_versions
from error_types import BuildFailedError
from logging_utils import Logger
from models import ProjectAnalysis, BuildOptions, BuildResult, Language


class PythonAdapter:
    name = "python-pyinstaller"

    def can_handle(self, analysis: ProjectAnalysis) -> bool:
        return Language.PYTHON in analysis.languages

    def build(self, analysis: ProjectAnalysis, options: BuildOptions, *, logger: Logger) -> BuildResult:
        project_root = analysis.root_dir
        # Try to locate entry point heuristically or use explicit
        if options.entrypoint is not None:
            entry = options.entrypoint
            if not entry.exists():
                raise BuildFailedError(f"Provided entrypoint not found: {entry}")
        py_files = [f.path for f in analysis.files if f.path.suffix == ".py"]
        entry: Optional[Path] = locals().get("entry")
        candidates = [p for p in py_files if p.name == "__main__.py"]
        if candidates:
            entry = candidates[0]
        elif len(py_files) == 1:
            entry = py_files[0]
        elif (project_root / "main.py").exists():
            entry = project_root / "main.py"

        if entry is None:
            raise BuildFailedError("Cannot determine Python entry point (__main__.py or main.py not found, multiple candidates exist)")

        output = options.output_path
        if output is None:
            output = project_root / (project_root.name + (".exe" if os.name == "nt" else ""))

        # PyInstaller command: pyinstaller --onefile -n <name> <entry>
        exe_name = output.stem
        cmd = ["pyinstaller", "--onefile", "--name", exe_name, str(entry)]

        co = ContainerOptions(
            enabled=options.containerize,
            engine=options.container_engine or "docker",
            image=options.container_image,
            network=options.container_network or "none",
        )
        run_tool(cmd, cwd=project_root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)

        # PyInstaller places output into dist/<name>[.exe]
        produced = project_root / "dist" / (exe_name + (".exe" if os.name == "nt" else ""))
        if not produced.exists():
            raise BuildFailedError(f"Expected PyInstaller output not found: {produced}")

        # Move/rename to desired output path
        if output != produced:
            output.parent.mkdir(parents=True, exist_ok=True)
            try:
                if output.exists():
                    output.unlink()
            except OSError:
                pass
            produced.replace(output)
        versions = collect_tool_versions([["pyinstaller", "--version"], ["python3", "--version"]], cwd=project_root, timeout=options.timeout_seconds, container=co, logger=logger)
        return BuildResult(output_file=output, adapter_name=self.name, tool_versions=versions)
