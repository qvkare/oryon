from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Dict, Any

from logging_utils import Logger


def _read_text(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return ""


def _deps_python(root: Path) -> dict:
    data: dict = {}
    req = root / "requirements.txt"
    if req.exists():
        pkgs = []
        for line in _read_text(req).splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            pkgs.append(line)
        data["requirements.txt"] = pkgs
    pyproj = root / "pyproject.toml"
    if pyproj.exists():
        data["pyproject.toml"] = True
    return data


def _deps_js(root: Path) -> dict:
    data: dict = {}
    pkg = root / "package.json"
    if pkg.exists():
        try:
            j = json.loads(_read_text(pkg) or "{}")
        except Exception:
            j = {}
        deps = j.get("dependencies", {})
        dev = j.get("devDependencies", {})
        data["package.json"] = {
            "dependencies": deps,
            "devDependencies": dev,
        }
    lock = root / "package-lock.json"
    if lock.exists():
        data["package-lock.json"] = True
    yarn = root / "yarn.lock"
    if yarn.exists():
        data["yarn.lock"] = True
    pnpm = root / "pnpm-lock.yaml"
    if pnpm.exists():
        data["pnpm-lock.yaml"] = True
    return data


def _deps_java(root: Path) -> dict:
    data: dict = {}
    pom = root / "pom.xml"
    if pom.exists():
        # Best-effort: list <groupId>:<artifactId>:<version> entries
        deps = []
        text = _read_text(pom)
        for m in re.finditer(r"<dependency>\s*<groupId>(.*?)</groupId>\s*<artifactId>(.*?)</artifactId>\s*(?:<version>(.*?)</version>)?\s*</dependency>", text, re.DOTALL):
            grp, art, ver = m.group(1), m.group(2), m.group(3) or ""
            deps.append({"groupId": grp, "artifactId": art, "version": ver})
        data["pom.xml"] = deps
    gradle = root / "build.gradle"
    if gradle.exists():
        data["build.gradle"] = True
    gradlekts = root / "build.gradle.kts"
    if gradlekts.exists():
        data["build.gradle.kts"] = True
    return data


def _deps_dotnet(root: Path) -> dict:
    data: dict = {}
    for csproj in root.glob("**/*.csproj"):
        text = _read_text(csproj)
        pkgs = re.findall(r"<PackageReference Include=\"(.*?)\" Version=\"(.*?)\"", text)
        if pkgs:
            data[str(csproj.relative_to(root))] = [{"package": p, "version": v} for p, v in pkgs]
    return data


def _deps_go(root: Path) -> dict:
    data: dict = {}
    gomod = root / "go.mod"
    if gomod.exists():
        mods = []
        for line in _read_text(gomod).splitlines():
            line = line.strip()
            if line.startswith("require "):
                # require (module version)
                parts = line.split()
                if len(parts) >= 3:
                    mods.append({"module": parts[1], "version": parts[2]})
        data["go.mod"] = mods or True
    return data


def _deps_rust(root: Path) -> dict:
    data: dict = {}
    cargo = root / "Cargo.toml"
    lock = root / "Cargo.lock"
    if cargo.exists():
        data["Cargo.toml"] = True
    if lock.exists():
        # List package names/versions from lock
        deps = []
        for line in _read_text(lock).splitlines():
            if line.startswith("name = "):
                name = line.split("=", 1)[1].strip().strip('"')
            elif line.startswith("version = "):
                version = line.split("=", 1)[1].strip().strip('"')
                if 'name' in locals():
                    deps.append({"name": name, "version": version})
                    del name
        data["Cargo.lock"] = deps or True
    return data


def _deps_cc(root: Path) -> dict:
    data: dict = {}
    if (root / "CMakeLists.txt").exists():
        data["CMakeLists.txt"] = True
    if (root / "Makefile").exists():
        data["Makefile"] = True
    return data


def write_dependencies(root: Path, *, output: Path, logger: Logger) -> None:
    root = root.resolve()
    info: Dict[str, Any] = {
        "root": str(root),
        "python": _deps_python(root),
        "javascript": _deps_js(root),
        "java": _deps_java(root),
        ".net": _deps_dotnet(root),
        "go": _deps_go(root),
        "rust": _deps_rust(root),
        "c_cpp": _deps_cc(root),
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(info, indent=2), encoding="utf-8")
    logger.info(f"Dependencies written to {output}")

