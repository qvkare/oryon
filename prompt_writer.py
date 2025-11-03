from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable

from logging_utils import Logger
from models import ProjectAnalysis, SummaryOptions
from fs_utils import read_small_text, should_exclude


SECRET_PATTERNS = [
    re.compile(r"-----BEGIN (?:RSA|EC|DSA)? ?PRIVATE KEY-----[\s\S]*?-----END .*?PRIVATE KEY-----", re.MULTILINE),
    re.compile(r"(?i)api[_-]?key\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}['\"]?"),
    re.compile(r"(?i)secret\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}['\"]?"),
    re.compile(r"(?i)password\s*[:=]\s*['\"][^'\"]+['\"]"),
    re.compile(r"AKIA[0-9A-Z]{16}"),  # AWS Access Key ID
    re.compile(r"ghp_[A-Za-z0-9]{36}"),  # GitHub token
    re.compile(r"github_pat_[A-Za-z0-9_]{82}"),
    re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"),  # Slack tokens
    re.compile(r"(?i)(DefaultEndpointsProtocol|AccountKey|AccountName)=[^;\n]+"),  # Azure conn strings
]


def redact_secrets(text: str) -> str:
    redacted = text
    for pat in SECRET_PATTERNS:
        redacted = pat.sub("<REDACTED>", redacted)
    return redacted


def write_project_summary(analysis: ProjectAnalysis, options: SummaryOptions, *, logger: Logger) -> None:
    logger.info("Generating project summary…")
    root = analysis.root_dir
    lines: list[str] = []
    lines.append(f"Project: {root.name}")
    langs = ", ".join(l.value for l in analysis.languages)
    lines.append(f"Languages: {langs or 'unknown'}")
    lines.append("")
    lines.append("File Tree (sanitized):")

    # Tree
    for af in sorted(analysis.files, key=lambda a: a.path.as_posix()):
        rel = af.path.relative_to(root)
        parts = rel.parts
        indent = "  " * (len(parts) - 1)
        lines.append(f"{indent}- {parts[-1]}")

    lines.append("")
    lines.append("Important Files (snippets):")

    max_files = options.max_files
    max_bytes_per_file = options.max_bytes_per_file
    count = 0
    for af in sorted(analysis.files, key=lambda a: a.size_bytes, reverse=True):
        if count >= max_files:
            break
        # Skip binary
        if af.is_binary:
            continue
        rel = af.path.relative_to(root).as_posix()
        snippet = read_small_text(af.path, max_bytes=max_bytes_per_file)
        if not snippet:
            continue
        snippet = redact_secrets(snippet)
        lines.append("")
        lines.append(f"## {rel}")
        lines.append("```")
        lines.append(snippet.strip())
        lines.append("```")
        count += 1

    content = "\n".join(lines)

    if options.output_path:
        options.output_path.parent.mkdir(parents=True, exist_ok=True)
        options.output_path.write_text(content, encoding="utf-8")
    else:
        logger.info("\n" + content)
