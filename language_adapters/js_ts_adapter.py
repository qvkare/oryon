from __future__ import annotations

import os
from pathlib import Path
from typing import Optional

from command_runner import which
from exec_runner import run_tool, ContainerOptions
from tooling_info import collect_tool_versions
from error_types import BuildFailedError, ToolNotFoundError
from logging_utils import Logger
from models import ProjectAnalysis, BuildOptions, BuildResult, Language


class JSTypescriptAdapter:
    name = "js-ts-bundler"

    def can_handle(self, analysis: ProjectAnalysis) -> bool:
        return Language.JAVASCRIPT_TYPESCRIPT in analysis.languages

    def build(self, analysis: ProjectAnalysis, options: BuildOptions, *, logger: Logger) -> BuildResult:
        project_root = analysis.root_dir
        out = options.output_path or (project_root / (project_root.name + ".bundle.js"))
        out.parent.mkdir(parents=True, exist_ok=True)

        # Prefer esbuild if available; else try bun; else try npx esbuild; else fail
        entry = str(options.entrypoint) if options.entrypoint else self._detect_entry(project_root)
        esbuild = which("esbuild")
        if esbuild:
            platform = options.platform or "browser"
            cmd = ["esbuild", entry, "--bundle", f"--platform={platform}", f"--outfile={str(out)}", "--minify"]
            co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
            run_tool(cmd, cwd=project_root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
            versions = collect_tool_versions([["esbuild", "--version"], ["node", "--version"]], cwd=project_root, timeout=options.timeout_seconds, container=co, logger=logger)
            return BuildResult(output_file=out, adapter_name=self.name + ":esbuild", tool_versions=versions)

        bun = which("bun")
        if bun:
            cmd = ["bun", "build", entry, "--minify", f"--out={str(out)}"]
            co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
            run_tool(cmd, cwd=project_root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
            # bun writes into folder; ensure expected path exists
            versions = collect_tool_versions([["bun", "--version"]], cwd=project_root, timeout=options.timeout_seconds, container=co, logger=logger)
            return BuildResult(output_file=out, adapter_name=self.name + ":bun", tool_versions=versions)

        npx = which("npx")
        if npx:
            platform = options.platform or "browser"
            cmd = ["npx", "-y", "esbuild", entry, "--bundle", f"--platform={platform}", f"--outfile={str(out)}", "--minify"]
            co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
            run_tool(cmd, cwd=project_root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
            versions = collect_tool_versions([["npx", "--version"], ["node", "--version"]], cwd=project_root, timeout=options.timeout_seconds, container=co, logger=logger)
            return BuildResult(output_file=out, adapter_name=self.name + ":npx-esbuild", tool_versions=versions)

        raise ToolNotFoundError("No JS bundler found (esbuild/bun/npx). Please install esbuild or bun.")

    def _detect_entry(self, project_root: Path) -> str:
        # Heuristics: check package.json main/module, else index.ts/js
        pkg = project_root / "package.json"
        if pkg.exists():
            try:
                import json
                data = json.loads(pkg.read_text(encoding="utf-8", errors="ignore"))
                for key in ("module", "main", "exports"):
                    v = data.get(key)
                    if isinstance(v, str):
                        p = (project_root / v).resolve()
                        if p.exists():
                            return str(p)
            except Exception:
                pass
        for name in ("src/index.tsx", "src/index.ts", "src/index.js", "index.ts", "index.js"):
            p = project_root / name
            if p.exists():
                return str(p)
        # Fallback: first .ts/.js file
        for f in project_root.glob("**/*.ts"):
            return str(f)
        for f in project_root.glob("**/*.js"):
            return str(f)
        # Ultimately fail
        raise BuildFailedError("Cannot determine JS/TS entry file (looked for package.json main/module or index.ts/js)")
