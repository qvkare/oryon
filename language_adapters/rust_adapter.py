from __future__ import annotations

import os
import re
from pathlib import Path

from command_runner import which
from exec_runner import run_tool, ContainerOptions
from tooling_info import collect_tool_versions
from error_types import BuildFailedError
from logging_utils import Logger
from models import ProjectAnalysis, BuildOptions, BuildResult, Language


class RustAdapter:
    name = "rust-cargo"

    def can_handle(self, analysis: ProjectAnalysis) -> bool:
        # Detect by Cargo.toml or .rs files
        if any(f.path.name == "Cargo.toml" for f in analysis.files):
            return True
        return any(str(f.path).endswith(".rs") for f in analysis.files)

    def build(self, analysis: ProjectAnalysis, options: BuildOptions, *, logger: Logger) -> BuildResult:
        project_root = analysis.root_dir
        if which("cargo") is None:
            raise BuildFailedError("cargo not found in PATH; install Rust toolchain")

        args = ["cargo", "build", "--release"]
        env = os.environ.copy()
        if options.target:
            args.extend(["--target", options.target])

        co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
        run_tool(args, cwd=project_root, timeout=options.timeout_seconds, env=env, logger=logger, container=co, sanitize_env=options.sanitize_env)

        # Determine release dir
        if options.target:
            release_dir = project_root / "target" / options.target / "release"
        else:
            release_dir = project_root / "target" / "release"
        if not release_dir.exists():
            raise BuildFailedError("Cargo build completed but release directory not found")

        # Try to read package name from Cargo.toml
        pkg_name = self._read_package_name(project_root / "Cargo.toml")
        if pkg_name:
            candidate = release_dir / (pkg_name + (".exe" if os.name == "nt" else ""))
            if candidate.exists():
                out = options.output_path or (project_root / pkg_name)
                out.parent.mkdir(parents=True, exist_ok=True)
                if out.exists():
                    try:
                        out.unlink()
                    except OSError:
                        pass
                candidate.replace(out)
                return BuildResult(output_file=out, adapter_name=self.name)

        # Fallback: pick largest executable in release dir
        bins = [p for p in release_dir.iterdir() if p.is_file() and os.access(p, os.X_OK)]
        if not bins:
            raise BuildFailedError("No executable produced in release directory")
        chosen = max(bins, key=lambda p: p.stat().st_size)
        out = options.output_path or (project_root / chosen.name)
        if out.exists():
            try:
                out.unlink()
            except OSError:
                pass
        chosen.replace(out)
        versions = collect_tool_versions([["rustc", "--version"], ["cargo", "--version"]], cwd=project_root, timeout=options.timeout_seconds, container=co, logger=logger)
        return BuildResult(output_file=out, adapter_name=self.name, tool_versions=versions)

    def _read_package_name(self, cargo_toml: Path) -> str | None:
        if not cargo_toml.exists():
            return None
        try:
            text = cargo_toml.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            return None
        # naive parse of [package] name = "..."
        pkg_section = False
        for line in text.splitlines():
            if line.strip().startswith("["):
                pkg_section = line.strip() == "[package]"
            elif pkg_section:
                m = re.match(r"name\s*=\s*\"([^\"]+)\"", line.strip())
                if m:
                    return m.group(1)
        return None
