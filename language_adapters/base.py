from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from logging_utils import Logger
from models import ProjectAnalysis, BuildOptions, BuildResult


@dataclass
class LanguageAdapter:
    name: str

    def can_handle(self, analysis: ProjectAnalysis) -> bool:  # pragma: no cover
        raise NotImplementedError

    def build(self, analysis: ProjectAnalysis, options: BuildOptions, *, logger: Logger) -> BuildResult:  # pragma: no cover
        raise NotImplementedError
