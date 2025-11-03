from __future__ import annotations

import os
import stat
from pathlib import Path

from command_runner import which
from exec_runner import run_tool, ContainerOptions
from tooling_info import collect_tool_versions
from error_types import BuildFailedError
from logging_utils import Logger
from models import ProjectAnalysis, BuildOptions, BuildResult


class CCppAdapter:
    name = "c-cpp-build"

    def can_handle(self, analysis: ProjectAnalysis) -> bool:
        # Detect C/C++ via common indicators
        if any(f.path.name == "CMakeLists.txt" for f in analysis.files):
            return True
        if any(f.path.name == "Makefile" for f in analysis.files):
            return True
        return any(str(f.path).endswith(ext) for f in analysis.files for ext in (".c", ".cc", ".cpp", ".cxx"))

    def build(self, analysis: ProjectAnalysis, options: BuildOptions, *, logger: Logger) -> BuildResult:
        root = analysis.root_dir
        out = options.output_path or (root / root.name)
        out.parent.mkdir(parents=True, exist_ok=True)

        # CMake path
        if any((root / "CMakeLists.txt").exists() for _ in [0]):
            if which("cmake") is None:
                raise BuildFailedError("cmake not found in PATH")
            bdir = root / ".oryon" / "cmake_build"
            bdir.mkdir(parents=True, exist_ok=True)
            co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
            run_tool(["cmake", "-S", str(root), "-B", str(bdir), "-DCMAKE_BUILD_TYPE=Release"], cwd=root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
            run_tool(["cmake", "--build", str(bdir), "--config", "Release", "--parallel"], cwd=root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
            produced = self._find_likely_executable(bdir)
            if produced is None:
                raise BuildFailedError("CMake did not produce an executable (looked for executable files in build dir)")
            if out.exists():
                try:
                    out.unlink()
                except OSError:
                    pass
            produced.replace(out)
            versions = collect_tool_versions([["cmake", "--version"]], cwd=root, timeout=options.timeout_seconds, container=co, logger=logger)
            return BuildResult(output_file=out, adapter_name=self.name + ":cmake", tool_versions=versions)

        # Makefile path
        if (root / "Makefile").exists():
            if which("make") is None:
                raise BuildFailedError("make not found in PATH")
            co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
            run_tool(["make", "-j"], cwd=root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
            produced = self._find_likely_executable(root)
            if produced is None:
                # also look under common dirs
                for sub in (root / "bin", root / "build", root / "out"):
                    if sub.exists():
                        produced = self._find_likely_executable(sub)
                        if produced:
                            break
            if produced is None:
                raise BuildFailedError("make completed but no executable found")
            if out.exists():
                try:
                    out.unlink()
                except OSError:
                    pass
            produced.replace(out)
            versions = collect_tool_versions([["make", "--version"]], cwd=root, timeout=options.timeout_seconds, container=co, logger=logger)
            return BuildResult(output_file=out, adapter_name=self.name + ":make", tool_versions=versions)

        # Single-source compile
        c_files = list(root.glob("*.c"))
        cpp_files = list(root.glob("*.cc")) + list(root.glob("*.cpp")) + list(root.glob("*.cxx"))
        if len(c_files) == 1 and not cpp_files:
            if which("gcc") is None:
                raise BuildFailedError("gcc not found in PATH")
            co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
            run_tool(["gcc", "-O2", str(c_files[0]), "-o", str(out)], cwd=root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
            versions = collect_tool_versions([["gcc", "--version"]], cwd=root, timeout=options.timeout_seconds, container=co, logger=logger)
            return BuildResult(output_file=out, adapter_name=self.name + ":gcc", tool_versions=versions)
        if len(cpp_files) == 1 and not c_files:
            compiler = "g++" if which("g++") else ("clang++" if which("clang++") else None)
            if not compiler:
                raise BuildFailedError("No C++ compiler found (g++/clang++)")
            co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
            run_tool([compiler, "-O2", str(cpp_files[0]), "-o", str(out)], cwd=root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
            versions = collect_tool_versions([[compiler, "--version"]], cwd=root, timeout=options.timeout_seconds, container=co, logger=logger)
            return BuildResult(output_file=out, adapter_name=self.name + f":{compiler}", tool_versions=versions)

        raise BuildFailedError("Could not determine build strategy for C/C++ project (need CMake, Makefile, or single source file)")

    def _find_likely_executable(self, base: Path) -> Path | None:
        candidates = []
        for p in base.rglob("*"):
            if not p.is_file():
                continue
            mode = p.stat().st_mode
            if os.name == "nt":
                if p.suffix.lower() == ".exe":
                    candidates.append(p)
            else:
                if mode & stat.S_IXUSR:
                    candidates.append(p)
        if not candidates:
            return None
        return max(candidates, key=lambda q: q.stat().st_size)
