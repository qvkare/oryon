from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Dict

from logging_utils import Logger
from models import ProjectAnalysis, BuildOptions


def _hash_str(h: hashlib._hashlib.HASH, s: str) -> None:  # type: ignore[attr-defined]
    h.update(s.encode("utf-8", errors="ignore"))


def compute_project_fingerprint(analysis: ProjectAnalysis) -> str:
    h = hashlib.sha256()
    _hash_str(h, str(analysis.root_dir))
    for lang in sorted(l.value for l in analysis.languages):
        _hash_str(h, lang)
    for af in sorted(analysis.files, key=lambda a: a.path.as_posix()):
        p = af.path
        try:
            st = p.stat()
            _hash_str(h, p.as_posix())
            _hash_str(h, str(st.st_size))
            _hash_str(h, str(int(st.st_mtime)))
        except OSError:
            continue
    return h.hexdigest()


def compute_build_fingerprint(analysis: ProjectAnalysis, options: BuildOptions, adapter_name: str) -> str:
    h = hashlib.sha256()
    _hash_str(h, compute_project_fingerprint(analysis))
    _hash_str(h, adapter_name)
    for s in [
        options.target or "",
        options.platform or "",
        options.arch or "",
        str(options.entrypoint or ""),
        str(options.containerize),
        options.container_engine or "",
        options.container_image or "",
        options.container_network or "",
    ]:
        _hash_str(h, s)
    # consider extra config minimally (keys only)
    for k in sorted((options.extra or {}).keys()):
        _hash_str(h, f"extra:{k}")
    return h.hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _cache_path(root: Path) -> Path:
    return root / ".oryon" / "cache.json"


def load_cache(root: Path) -> Dict[str, Any]:
    p = _cache_path(root)
    if not p.exists():
        return {}
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return {}


def save_cache(root: Path, data: Dict[str, Any]) -> None:
    p = _cache_path(root)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2), encoding="utf-8")


def get_cached_entry(cache: Dict[str, Any], adapter_name: str, output_path: Path) -> Dict[str, Any] | None:
    ent = cache.get(adapter_name)
    if not ent:
        return None
    if ent.get("output") != str(output_path):
        return None
    return ent


def set_cached_entry(cache: Dict[str, Any], adapter_name: str, output_path: Path, fingerprint: str, artifact_sha: str) -> None:
    cache[adapter_name] = {
        "output": str(output_path),
        "fingerprint": fingerprint,
        "artifact_sha256": artifact_sha,
    }

