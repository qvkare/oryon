from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any, Dict, List

from deps_writer import _deps_python, _deps_js, _deps_java, _deps_dotnet, _deps_go, _deps_rust, _deps_cc
from logging_utils import Logger


def generate_cyclonedx(root: Path) -> Dict[str, Any]:
    root = root.resolve()
    deps = {
        "python": _deps_python(root),
        "javascript": _deps_js(root),
        "java": _deps_java(root),
        ".net": _deps_dotnet(root),
        "go": _deps_go(root),
        "rust": _deps_rust(root),
        "c_cpp": _deps_cc(root),
    }
    components: List[Dict[str, Any]] = []

    # Python
    for spec in deps.get("python", {}).get("requirements.txt", []) or []:
        name = spec
        version = None
        if "==" in spec:
            name, version = spec.split("==", 1)
        components.append({
            "type": "library",
            "name": name,
            "version": version or "",
            "purl": f"pkg:pypi/{name}@{version}" if version else f"pkg:pypi/{name}",
        })

    # JavaScript
    pkg = deps.get("javascript", {}).get("package.json", {})
    for name, version in (pkg.get("dependencies", {}) or {}).items():
        components.append({
            "type": "library",
            "name": name,
            "version": version,
            "purl": f"pkg:npm/{name}@{version}",
        })

    # Java (Maven)
    for d in deps.get("java", {}).get("pom.xml", []) or []:
        gid = d.get("groupId", "")
        art = d.get("artifactId", "")
        ver = d.get("version", "")
        name = f"{gid}:{art}" if gid else art
        components.append({
            "type": "library",
            "name": name,
            "version": ver,
            "purl": f"pkg:maven/{gid}/{art}@{ver}" if gid and art and ver else None,
        })

    # .NET
    for proj, pkgs in (deps.get(".net", {}) or {}).items():
        for item in pkgs:
            name = item.get("package", "")
            ver = item.get("version", "")
            components.append({
                "type": "library",
                "name": name,
                "version": ver,
                "purl": f"pkg:nuget/{name}@{ver}" if name and ver else None,
            })

    # Go (best-effort from go.mod lines)
    for item in (deps.get("go", {}).get("go.mod", []) or []):
        name = item.get("module", "")
        ver = item.get("version", "")
        components.append({
            "type": "library",
            "name": name,
            "version": ver,
            "purl": f"pkg:golang/{name}@{ver}" if name and ver else None,
        })

    # Rust from Cargo.lock
    for item in (deps.get("rust", {}).get("Cargo.lock", []) or []):
        name = item.get("name", "")
        ver = item.get("version", "")
        components.append({
            "type": "library",
            "name": name,
            "version": ver,
            "purl": f"pkg:cargo/{name}@{ver}" if name and ver else None,
        })

    bom = {
        "bomFormat": "CycloneDX",
        "specVersion": "1.4",
        "version": 1,
        "metadata": {
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "tools": [{"vendor": "oryon", "name": "oryon", "version": "0.1.0"}],
        },
        "components": components,
    }
    return bom


def write_cyclonedx(root: Path, out: Path, *, logger: Logger) -> None:
    bom = generate_cyclonedx(root)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(bom, indent=2), encoding="utf-8")
    logger.info(f"SBOM (CycloneDX) written to {out}")

