from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import List

from logging_utils import Logger
from models import ProjectAnalysis, AnalysisFile, Language, IgnoreRules
from fs_utils import iter_project_files, read_small_text, is_binary_data
from error_types import InvalidInputError


def _detect_languages(root: Path, files: List[Path]) -> List[Language]:
    # Heuristics based on existence of language-specific files
    langs: set[Language] = set()
    names = {p.name.lower() for p in files}
    rels = {str(p.relative_to(root)).lower() for p in files}

    def has_any(*candidates: str) -> bool:
        cset = set(s.lower() for s in candidates)
        return any(n in cset for n in names) or any(any(r.endswith(x) for x in cset) for r in rels)

    if has_any("package.json", "tsconfig.json", "vite.config.ts", "vite.config.js"):
        langs.add(Language.JAVASCRIPT_TYPESCRIPT)
    if has_any("requirements.txt", "pyproject.toml", "setup.py", "poetry.lock"):
        langs.add(Language.PYTHON)
    if has_any("pom.xml", "build.gradle", "build.gradle.kts"):
        langs.add(Language.JAVA)
    if any(str(p).lower().endswith(".csproj") or str(p).lower().endswith(".sln") for p in files):
        langs.add(Language.DOTNET)
    if has_any("go.mod"):
        langs.add(Language.GO)

    # Fallback by extensions
    if not langs:
        for p in files:
            s = str(p).lower()
            if s.endswith((".js", ".ts", ".jsx", ".tsx")):
                langs.add(Language.JAVASCRIPT_TYPESCRIPT)
            elif s.endswith(".py"):
                langs.add(Language.PYTHON)
            elif s.endswith((".java", ".jar")):
                langs.add(Language.JAVA)
            elif s.endswith((".cs", ".fs", ".vb")):
                langs.add(Language.DOTNET)
            elif s.endswith((".go",)):
                langs.add(Language.GO)

    return list(langs) or [Language.UNKNOWN]


def analyze_project(project_input: str, *, ignore: IgnoreRules, logger: Logger, threads: int = 0) -> ProjectAnalysis:
    root = Path(project_input).resolve()
    if not root.exists():
        raise InvalidInputError(f"Project path not found: {root}")
    if not root.is_dir():
        raise InvalidInputError("Project input must be a directory path (Git URLs not yet supported in this build)")

    logger.info(f"Analyzing project: {root}")
    files: List[Path] = list(iter_project_files(root, ignore))
    afiles: List[AnalysisFile] = []
    def inspect(p: Path) -> AnalysisFile | None:
        try:
            size = p.stat().st_size
            with open(p, "rb") as f:
                chunk = f.read(4096)
                is_bin = is_binary_data(chunk)
            return AnalysisFile(path=p, size_bytes=size, is_binary=is_bin)
        except OSError:
            return None

    if threads and threads > 1:
        try:
            from concurrent.futures import ThreadPoolExecutor
            with ThreadPoolExecutor(max_workers=threads) as ex:
                for res in ex.map(inspect, files):
                    if res is not None:
                        afiles.append(res)
        except Exception:
            for p in files:
                r = inspect(p)
                if r is not None:
                    afiles.append(r)
    else:
        for p in files:
            r = inspect(p)
            if r is not None:
                afiles.append(r)

    languages = _detect_languages(root, [a.path for a in afiles])
    metadata = {}
    if any(a.path.name == "package.json" for a in afiles):
        metadata["node"] = "true"
    if any(a.path.name == "requirements.txt" for a in afiles):
        metadata["reqs"] = "true"

    return ProjectAnalysis(root_dir=root, languages=languages, files=afiles, metadata=metadata)
