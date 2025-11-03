from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any, Dict, List

from deps_writer import _deps_python, _deps_js, _deps_java, _deps_dotnet, _deps_go, _deps_rust, _deps_cc
from logging_utils import Logger


def generate_spdx(root: Path) -> Dict[str, Any]:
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
    packages: List[Dict[str, Any]] = []

    spdx_id = 0

    def pkg(name: str, version: str | None, supplier: str | None = None, purl: str | None = None) -> Dict[str, Any]:
        nonlocal spdx_id
        spdx_id += 1
        return {
            "SPDXID": f"SPDXRef-Package-{spdx_id}",
            "name": name,
            "versionInfo": version or "",
            "downloadLocation": "NOASSERTION",
            "supplier": supplier or "NOASSERTION",
            "checksums": [],
            "externalRefs": ([{"referenceType": "purl", "referenceLocator": purl}] if purl else []),
            "licenseConcluded": "NOASSERTION",
            "licenseDeclared": "NOASSERTION",
        }

    # Python
    for spec in deps.get("python", {}).get("requirements.txt", []) or []:
        name = spec
        version = None
        if "==" in spec:
            name, version = spec.split("==", 1)
        packages.append(pkg(name, version, purl=(f"pkg:pypi/{name}@{version}" if version else f"pkg:pypi/{name}")))

    # JavaScript
    pkgjson = deps.get("javascript", {}).get("package.json", {})
    for name, version in (pkgjson.get("dependencies", {}) or {}).items():
        packages.append(pkg(name, version, purl=f"pkg:npm/{name}@{version}"))

    # Java
    for d in deps.get("java", {}).get("pom.xml", []) or []:
        gid = d.get("groupId", "")
        art = d.get("artifactId", "")
        ver = d.get("version", "")
        name = f"{gid}:{art}" if gid else art
        purl = f"pkg:maven/{gid}/{art}@{ver}" if gid and art and ver else None
        packages.append(pkg(name, ver, purl=purl))

    # .NET
    for proj, pkgs in (deps.get(".net", {}) or {}).items():
        for item in pkgs:
            name = item.get("package", "")
            ver = item.get("version", "")
            packages.append(pkg(name, ver, purl=(f"pkg:nuget/{name}@{ver}" if name and ver else None)))

    # Go
    for item in (deps.get("go", {}).get("go.mod", []) or []):
        name = item.get("module", "")
        ver = item.get("version", "")
        packages.append(pkg(name, ver, purl=(f"pkg:golang/{name}@{ver}" if name and ver else None)))

    # Rust
    for item in (deps.get("rust", {}).get("Cargo.lock", []) or []):
        name = item.get("name", "")
        ver = item.get("version", "")
        packages.append(pkg(name, ver, purl=(f"pkg:cargo/{name}@{ver}" if name and ver else None)))

    doc = {
        "spdxVersion": "SPDX-2.3",
        "dataLicense": "CC0-1.0",
        "SPDXID": "SPDXRef-DOCUMENT",
        "name": f"oryon-sbom-{int(time.time())}",
        "documentNamespace": f"http://spdx.org/spdxdocs/oryon-{int(time.time())}",
        "creationInfo": {
            "creators": ["Tool: oryon/0.1.0"],
            "created": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        },
        "packages": packages,
    }
    return doc


def write_spdx(root: Path, out: Path, *, logger: Logger) -> None:
    doc = generate_spdx(root)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(doc, indent=2), encoding="utf-8")
    logger.info(f"SBOM (SPDX) written to {out}")

