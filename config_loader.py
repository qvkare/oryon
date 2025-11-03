from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from logging_utils import Logger


def _parse_minimal_yaml(text: str) -> Dict[str, Any]:
    data: Dict[str, Any] = {}
    current_list_key: str | None = None
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("-") and current_list_key:
            item = line[1:].strip()
            data.setdefault(current_list_key, []).append(_coerce_scalar(item))
            continue
        if ":" in line:
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip()
            if val == "" or val == "|" or val == ">":
                # start of block or list to follow
                current_list_key = key
                if current_list_key not in data:
                    data[current_list_key] = []
            else:
                current_list_key = None
                if val.startswith("["):
                    try:
                        data[key] = json.loads(val)
                    except Exception:
                        data[key] = val
                else:
                    data[key] = _coerce_scalar(val)
    return data


def _coerce_scalar(val: str):
    l = val.lower()
    if l in ("true", "false"):
        return l == "true"
    if l in ("null", "none"):
        return None
    # quoted string
    if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
        return val[1:-1]
    # int
    try:
        return int(val)
    except ValueError:
        pass
    # float
    try:
        return float(val)
    except ValueError:
        pass
    return val


def load_config(project_root: Path, config_path: str | None, *, logger: Logger, profile: str | None = None) -> dict:
    # Determine config file
    candidates: list[Path] = []
    if config_path:
        candidates.append(Path(config_path))
    else:
        for name in ("oryon.yml", "oryon.yaml", "oryon.json"):
            p = project_root / name
            if p.exists():
                candidates.append(p)
                break

    if not candidates:
        return {}

    p = candidates[0]
    try:
        text = p.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        logger.warn(f"Config file unreadable: {p}")
        return {}

    try:
        if p.suffix.lower() == ".json":
            cfg = json.loads(text)
        else:
            cfg = _parse_minimal_yaml(text)
        if not isinstance(cfg, dict):
            return {}
        # Merge profile if specified
        if profile and isinstance(cfg.get("profiles"), dict):
            pr = cfg["profiles"].get(profile)
            if isinstance(pr, dict):
                merged = dict(cfg)
                merged.update(pr)
                return merged
        return cfg
    except Exception as e:
        logger.warn(f"Failed to parse config file {p}: {e}")
        return {}
