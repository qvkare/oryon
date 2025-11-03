from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Sequence, Optional, Dict, List, Any


class Language(Enum):
    UNKNOWN = "unknown"
    JAVASCRIPT_TYPESCRIPT = "javascript_typescript"
    PYTHON = "python"
    JAVA = "java"
    DOTNET = ".net"
    GO = "go"


@dataclass
class AnalysisFile:
    path: Path
    size_bytes: int
    is_binary: bool


@dataclass
class ProjectAnalysis:
    root_dir: Path
    languages: List[Language]
    files: List[AnalysisFile]
    metadata: Dict[str, str] = field(default_factory=dict)

    def pretty(self) -> str:
        langs = ", ".join(l.value for l in self.languages) or Language.UNKNOWN.value
        files_count = len(self.files)
        md = ", ".join(f"{k}={v}" for k, v in self.metadata.items())
        return f"root={self.root_dir} | langs=[{langs}] | files={files_count} | {md}"


@dataclass
class BuildOptions:
    output_path: Optional[Path] = None
    target: Optional[str] = None
    platform: Optional[str] = None
    arch: Optional[str] = None
    timeout_seconds: int = 1800
    dry_run: bool = False
    entrypoint: Optional[Path] = None
    accept_risk: bool = False
    threads: int = 0
    # Containerization
    containerize: bool = False
    container_engine: Optional[str] = None
    container_image: Optional[str] = None
    container_network: Optional[str] = None
    # Manifest
    manifest_out: Optional[Path] = None
    extra: Dict[str, Any] = field(default_factory=dict)
    # Multi-build
    multi: bool = False
    output_dir: Optional[Path] = None
    # Env sanitization
    sanitize_env: bool = True
    # Cache
    use_cache: bool = False


@dataclass
class BuildResult:
    output_file: Path
    adapter_name: str
    tool_versions: Dict[str, str] = field(default_factory=dict)


@dataclass
class SummaryOptions:
    output_path: Optional[Path] = None
    max_files: int = 200
    max_bytes_per_file: int = 16 * 1024


@dataclass
class IgnoreRules:
    root_dir: Path
    patterns: List[str] = field(default_factory=list)
    # Fast-exclude directories normalized to lowercase names
    excluded_dirs: List[str] = field(default_factory=list)
    excluded_file_globs: List[str] = field(default_factory=list)
    included_file_globs: List[str] = field(default_factory=list)
