from __future__ import annotations

from pathlib import Path
from typing import List

from logging_utils import Logger
from models import ProjectAnalysis, BuildOptions, BuildResult, Language
from error_types import BuildFailedError
from cache_utils import (
    compute_build_fingerprint,
    load_cache,
    save_cache,
    get_cached_entry,
    set_cached_entry,
    sha256_file,
)
from exec_runner import ContainerOptions
from tooling_info import collect_tool_versions
from language_adapters import (
    PythonAdapter,
    JSTypescriptAdapter,
    JavaAdapter,
    DotNetAdapter,
    GoAdapter,
)


def build_project(analysis: ProjectAnalysis, options: BuildOptions, *, logger: Logger) -> BuildResult:
    adapters = [
        PythonAdapter(),
        JSTypescriptAdapter(),
        JavaAdapter(),
        DotNetAdapter(),
        GoAdapter(),
        RustAdapter(),
        CCppAdapter(),
    ]

    # Select adapter by language priority order
    for adapter in adapters:
        if adapter.can_handle(analysis):
            logger.info(f"Using adapter: {adapter.name}")
            # Cache check
            if options.use_cache and options.output_path:
                # include tool versions in fingerprint to avoid stale cache across upgrades
                co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
                ver_cmds = _version_cmds_for_adapter(adapter.name)
                versions = collect_tool_versions(ver_cmds, cwd=analysis.root_dir, timeout=10, container=co, logger=logger)
                salt = "|".join(sorted(versions.values())) if versions else ""
                base_fp = compute_build_fingerprint(analysis, options, adapter.name)
                import hashlib
                fp = hashlib.sha256((base_fp + salt).encode()).hexdigest()
                cache = load_cache(analysis.root_dir)
                ent = get_cached_entry(cache, adapter.name, options.output_path)
                if ent and ent.get("fingerprint") == fp and options.output_path.exists():
                    try:
                        cur_sha = sha256_file(options.output_path)
                        if cur_sha == ent.get("artifact_sha256"):
                            logger.info("Cache hit: skipping build")
                            return BuildResult(output_file=options.output_path, adapter_name=adapter.name)
                    except Exception:
                        pass
            res = adapter.build(analysis, options, logger=logger)
            # Save cache
            if options.use_cache and options.output_path and res.output_file.exists():
                try:
                    co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
                    ver_cmds = _version_cmds_for_adapter(adapter.name)
                    versions = collect_tool_versions(ver_cmds, cwd=analysis.root_dir, timeout=10, container=co, logger=logger)
                    salt = "|".join(sorted(versions.values())) if versions else ""
                    base_fp = compute_build_fingerprint(analysis, options, adapter.name)
                    import hashlib
                    fp = hashlib.sha256((base_fp + salt).encode()).hexdigest()
                    sha = sha256_file(res.output_file)
                    cache = load_cache(analysis.root_dir)
                    set_cached_entry(cache, adapter.name, options.output_path, fp, sha)
                    save_cache(analysis.root_dir, cache)
                except Exception:
                    pass
            return res

    # If none matched
    langs = ", ".join(l.value for l in analysis.languages)
    raise BuildFailedError(f"No suitable adapter found for languages: [{langs or 'unknown'}]")


def build_project_multi(analysis: ProjectAnalysis, options: BuildOptions, *, logger: Logger) -> list[BuildResult]:
    adapters = [
        PythonAdapter(),
        JSTypescriptAdapter(),
        JavaAdapter(),
        DotNetAdapter(),
        GoAdapter(),
        RustAdapter(),
        CCppAdapter(),
    ]
    results: list[BuildResult] = []
    matched = [a for a in adapters if a.can_handle(analysis)]
    if not matched:
        langs = ", ".join(l.value for l in analysis.languages)
        raise BuildFailedError(f"No suitable adapters for languages: [{langs or 'unknown'}]")
    outdir = options.output_dir or (analysis.root_dir / ".oryon" / "artifacts")
    outdir.mkdir(parents=True, exist_ok=True)
    for adapter in matched:
        logger.info(f"Building with adapter: {adapter.name}")
        # Derive per-adapter output filename if not provided
        template = (options.extra.get("artifact_template") if isinstance(options.extra, dict) else None) or "{project}.{adapter}"
        name = template.format(project=analysis.root_dir.name, adapter=adapter.name.replace(':','_'))
        # Choose extension heuristics
        ext = ""
        if "python" in adapter.name:
            ext = ".exe" if (options.target or "").startswith("win") else ""
        elif "js" in adapter.name:
            ext = ".bundle.js"
        elif "java" in adapter.name:
            ext = ".jar"
        elif "net" in adapter.name:
            ext = ".exe" if (options.target or "").startswith("win") else ""
        # else keep no extension
        per_out = outdir / (name + ext)
        local_opts = BuildOptions(**{**options.__dict__})
        local_opts.output_path = per_out
        # Cache check for each adapter
        if options.use_cache:
            co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
            ver_cmds = _version_cmds_for_adapter(adapter.name)
            versions = collect_tool_versions(ver_cmds, cwd=analysis.root_dir, timeout=10, container=co, logger=logger)
            salt = "|".join(sorted(versions.values())) if versions else ""
            base_fp = compute_build_fingerprint(analysis, local_opts, adapter.name)
            import hashlib
            fp = hashlib.sha256((base_fp + salt).encode()).hexdigest()
            cache = load_cache(analysis.root_dir)
            ent = get_cached_entry(cache, adapter.name, per_out)
            if ent and ent.get("fingerprint") == fp and per_out.exists():
                try:
                    if sha256_file(per_out) == ent.get("artifact_sha256"):
                        logger.info("Cache hit: skipping build")
                        results.append(BuildResult(output_file=per_out, adapter_name=adapter.name))
                        continue
                except Exception:
                    pass
        res = adapter.build(analysis, local_opts, logger=logger)
        if options.use_cache and res.output_file.exists():
            try:
                co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
                ver_cmds = _version_cmds_for_adapter(adapter.name)
                versions = collect_tool_versions(ver_cmds, cwd=analysis.root_dir, timeout=10, container=co, logger=logger)
                salt = "|".join(sorted(versions.values())) if versions else ""
                base_fp = compute_build_fingerprint(analysis, local_opts, adapter.name)
                import hashlib
                fp = hashlib.sha256((base_fp + salt).encode()).hexdigest()
                sha = sha256_file(res.output_file)
                cache = load_cache(analysis.root_dir)
                set_cached_entry(cache, adapter.name, per_out, fp, sha)
                save_cache(analysis.root_dir, cache)
            except Exception:
                pass
        results.append(res)
    return results


def _version_cmds_for_adapter(adapter_name: string) -> list[list[str]]:  # type: ignore[name-defined]
    name = adapter_name
    if name.startswith("python"):
        return [["pyinstaller", "--version"], ["python3", "--version"]]
    if name.startswith("js-ts") or "js" in name:
        # we try esbuild and node
        return [["esbuild", "--version"], ["node", "--version"], ["bun", "--version"], ["npx", "--version"]]
    if name.startswith("java"):
        return [["java", "-version"], ["mvn", "-v"], ["gradle", "-v"]]
    if "net" in name:
        return [["dotnet", "--version"]]
    if "go" in name:
        return [["go", "version"]]
    if "rust" in name:
        return [["rustc", "--version"], ["cargo", "--version"]]
    if "c-cpp" in name or "c-cpp-build" in name:
        return [["cmake", "--version"], ["make", "--version"], ["gcc", "--version"], ["g++", "--version"], ["clang++", "--version"]]
    return []
