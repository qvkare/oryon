from __future__ import annotations

from pathlib import Path
from typing import List

from logging_utils import Logger
from models import ProjectAnalysis, Language
from command_runner import which


def check_prereqs(analysis: ProjectAnalysis, *, logger: Logger) -> str:
    lines: List[str] = []
    lines.append(f"Project: {analysis.root_dir}")
    langs = ", ".join(l.value for l in analysis.languages)
    lines.append(f"Detected languages: {langs or 'unknown'}")
    lines.append("")

    # Map language to required tools
    checks = []
    if Language.PYTHON in analysis.languages:
        checks.append(("python", ["python3", "pyinstaller"]))
    if Language.JAVASCRIPT_TYPESCRIPT in analysis.languages:
        checks.append(("javascript_typescript", ["esbuild", "bun", "npx", "node"]))
    if Language.JAVA in analysis.languages:
        checks.append(("java", ["java", "mvn", "gradle"]))
    if Language.DOTNET in analysis.languages:
        checks.append((".net", ["dotnet"]))
    if Language.GO in analysis.languages:
        checks.append(("go", ["go"]))

    if any(str(f.path).endswith(('.rs', 'Cargo.toml')) for f in analysis.files):
        checks.append(("rust", ["cargo", "rustc"]))
    if any(str(f.path).endswith(('.c', '.cc', '.cpp', '.cxx', 'CMakeLists.txt', 'Makefile')) for f in analysis.files):
        checks.append(("c_cpp", ["cmake", "make", "gcc", "g++", "clang++"]))

    for name, tools in checks:
        lines.append(f"[{name}] toolchain:")
        for t in tools:
            p = which(t)
            status = "OK" if p else "MISSING"
            lines.append(f"  - {t:10} : {status} {('('+p+')') if p else ''}")
        lines.append("")

    lines.append("Tips:")
    lines.append("- You can use containerized builds to avoid local installs: --containerize --container-image <image>.")
    lines.append("- For Java shrink: install ProGuard and set java_proguard_config or java_proguard_auto in config.")
    lines.append("- Use --accept-risk to acknowledge toolchains may run project scripts/plugins.")

    return "\n".join(lines)

