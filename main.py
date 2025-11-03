import argparse
import sys
from pathlib import Path

from logging_utils import Logger, LogLevel
from error_types import OryonError
from models import BuildOptions, SummaryOptions
from core_analyzer import analyze_project
from bundler_engine import build_project
from prompt_writer import write_project_summary
from ignore_rules import load_ignore_rules
from git_utils import is_git_url, checkout_repo
from config_loader import load_config
from manifest_writer import write_manifest
from deps_writer import write_dependencies
from doctor import check_prereqs
from utils import remove_oryon_dirs


def _add_common_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("project", type=str, help="Path to project directory or Git URL")
    parser.add_argument("-o", "--output", type=str, default=None, help="Output file path")
    parser.add_argument("--target", type=str, default=None, help="Target runtime or OS (e.g., win-x64, linux-x64)")
    parser.add_argument("--platform", type=str, default=None, help="Target platform override")
    parser.add_argument("--arch", type=str, default=None, help="Target architecture override")
    parser.add_argument("--exclude-file", type=str, default=None, help="Path to extra exclude patterns file")
    parser.add_argument("--exclude", action="append", default=None, help="Additional glob exclude pattern (repeatable)")
    parser.add_argument("--include", action="append", default=None, help="Force-include glob pattern (repeatable)")
    parser.add_argument("--config", type=str, default=None, help="Optional config file (oryon.yml/yaml/json)")
    parser.add_argument("--profile", type=str, default=None, help="Optional config profile to merge")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose logging")
    parser.add_argument("--log-file", type=str, default=None, help="Write logs to file")
    parser.add_argument("--dry-run", action="store_true", help="Only analyze and plan, do not build")
    parser.add_argument("--timeout", type=int, default=1800, help="Per-tool timeout seconds (default 1800)")
    parser.add_argument("--entry", type=str, default=None, help="Optional explicit entrypoint (adapter-specific)")
    parser.add_argument("--accept-risk", action="store_true", help="Acknowledge that external build tools may execute project-defined scripts/plugins")
    parser.add_argument("--threads", type=int, default=0, help="Thread count for analysis (0=auto)")
    parser.add_argument("--containerize", action="store_true", help="Run build inside a container")
    parser.add_argument("--container-engine", type=str, default="docker", help="Container engine: docker or podman")
    parser.add_argument("--container-image", type=str, default=None, help="Container image to use for build")
    parser.add_argument("--container-network", type=str, default="none", help="Container network mode (none|bridge|host)")
    parser.add_argument("--manifest-out", type=str, default=None, help="Write build manifest JSON to this path")
    parser.add_argument("--multi", action="store_true", help="Build with all matching adapters (multi-language projects)")
    parser.add_argument("--output-dir", type=str, default=None, help="When --multi, write all artifacts to this directory")
    parser.add_argument("--no-sanitize-env", action="store_true", help="Do not sanitize environment variables passed to toolchains")
    parser.add_argument("--deps-out", type=str, default=None, help="Write extracted dependencies to JSON")
    parser.add_argument("--sbom-out", type=str, default=None, help="Write CycloneDX SBOM to JSON")
    parser.add_argument("--spdx-out", type=str, default=None, help="Write SPDX SBOM to JSON")
    parser.add_argument("--write-checksum-files", action="store_true", help="Write <artifact>.sha256 files next to outputs")
    parser.add_argument("--use-cache", action="store_true", help="Enable build cache (skip if inputs/options unchanged)")
    parser.add_argument("--keep-tmp", action="store_true", help="Keep temporary directories (e.g., cloned repos)")


def build_cmd(args: argparse.Namespace, logger: Logger) -> int:
    project_input = args.project
    output_path = Path(args.output) if args.output else None

    try:
        checkout = None
        proj_path = project_input
        if is_git_url(project_input):
            tmp_base = Path(".oryon") / "tmp"
            logger.info(f"Cloning repository: {project_input}")
            checkout = checkout_repo(project_input, base_tmp=tmp_base, logger=logger)
            proj_path = str(checkout.path)

        # Load config from file if exists
        cfg = load_config(Path(proj_path), args.config, logger=logger, profile=args.profile)

        ignore = load_ignore_rules(
            proj_path,
            extra_file=args.exclude_file,
            extra_patterns=args.exclude or [],
            include_patterns=(args.include or []) + (cfg.get("include") or [] if isinstance(cfg.get("include"), list) else []),
            logger=logger,
        )
        # merge config excludes
        cfg_ex = cfg.get("exclude") if isinstance(cfg.get("exclude"), list) else []
        ignore.patterns.extend([x for x in cfg_ex if isinstance(x, str)])

        analysis = analyze_project(
            proj_path,
            ignore=ignore,
            logger=logger,
            threads=int(cfg.get("threads", args.threads or 0)),
        )

        opt_target = (args.target or cfg.get("target"))
        opt_platform = (args.platform or cfg.get("platform"))
        opt_arch = (args.arch or cfg.get("arch"))
        opt_timeout = int(cfg.get("timeout", args.timeout))
        opt_entry = Path(args.entry).resolve() if args.entry else (Path(cfg.get("entry")).resolve() if cfg.get("entry") else None)
        options = BuildOptions(
            output_path=output_path,
            target=opt_target,
            platform=opt_platform,
            arch=opt_arch,
            timeout_seconds=opt_timeout,
            dry_run=args.dry_run,
            entrypoint=opt_entry,
            accept_risk=args.accept_risk,
            threads=int(cfg.get("threads", args.threads or 0)),
            containerize=bool(cfg.get("containerize", args.containerize)),
            container_engine=str(cfg.get("container_engine", args.container_engine or "docker")),
            container_image=str(cfg.get("container_image", args.container_image or "")) or None,
            container_network=str(cfg.get("container_network", args.container_network or "none")),
            manifest_out=Path(args.manifest_out) if args.manifest_out else (Path(cfg.get("manifest_out")) if cfg.get("manifest_out") else None),
            extra=cfg,
            multi=bool(args.multi),
            output_dir=Path(args.output_dir) if args.output_dir else None,
            sanitize_env=not args.no_sanitize_env,
            use_cache=bool(args.use_cache or cfg.get("use_cache", False)),
        )

        if args.dry_run:
            logger.info("Dry-run complete. Analysis summary:")
            logger.info(analysis.pretty())
            return 0

        if not args.accept_risk:
            logger.warn("Building may invoke external toolchains that execute project-defined scripts or plugins. Use --accept-risk to suppress this warning.")
        if options.multi:
            from bundler_engine import build_project_multi
            results = build_project_multi(analysis, options, logger=logger)
            for r in results:
                logger.info(f"Build succeeded: {r.output_file} ({r.adapter_name})")
            if options.manifest_out:
                write_manifest(analysis, results, options, logger=logger)
            if args.deps_out:
                write_dependencies(analysis.root_dir, output=Path(args.deps_out), logger=logger)
            if args.sbom_out:
                from sbom_writer import write_cyclonedx
                write_cyclonedx(analysis.root_dir, Path(args.sbom_out), logger=logger)
            if args.spdx_out:
                from sbom_spdx_writer import write_spdx
                write_spdx(analysis.root_dir, Path(args.spdx_out), logger=logger)
            if args.write_checksum_files:
                from cache_utils import sha256_file
                for r in results:
                    p = Path(r.output_file)
                    try:
                        h = sha256_file(p)
                        (p.parent / (p.name + ".sha256")).write_text(f"{h}  {p.name}\n", encoding="utf-8")
                    except Exception:
                        pass
        else:
            build_result = build_project(analysis, options, logger=logger)
            logger.info(f"Build succeeded: {build_result.output_file}")
            if options.manifest_out:
                write_manifest(analysis, build_result, options, logger=logger)
            if args.deps_out:
                write_dependencies(analysis.root_dir, output=Path(args.deps_out), logger=logger)
            if args.sbom_out:
                from sbom_writer import write_cyclonedx
                write_cyclonedx(analysis.root_dir, Path(args.sbom_out), logger=logger)
            if args.spdx_out:
                from sbom_spdx_writer import write_spdx
                write_spdx(analysis.root_dir, Path(args.spdx_out), logger=logger)
            if args.write_checksum_files:
                from cache_utils import sha256_file
                p = Path(build_result.output_file)
                try:
                    h = sha256_file(p)
                    (p.parent / (p.name + ".sha256")).write_text(f"{h}  {p.name}\n", encoding="utf-8")
                except Exception:
                    pass
        return 0
    except OryonError as e:
        logger.error(f"Error: {e}")
        return 2
    finally:
        try:
            if 'checkout' in locals() and checkout and checkout.should_cleanup and not args.keep_tmp:
                import shutil
                shutil.rmtree(checkout.path, ignore_errors=True)
        except Exception:
            logger.warn("Warning: failed to cleanup temporary checkout directory")


def summary_cmd(args: argparse.Namespace, logger: Logger) -> int:
    project_input = args.project
    output_path = Path(args.output) if args.output else None

    try:
        checkout = None
        proj_path = project_input
        if is_git_url(project_input):
            tmp_base = Path(".oryon") / "tmp"
            logger.info(f"Cloning repository: {project_input}")
            checkout = checkout_repo(project_input, base_tmp=tmp_base, logger=logger)
            proj_path = str(checkout.path)

        cfg = load_config(Path(proj_path), args.config, logger=logger)
        ignore = load_ignore_rules(
            proj_path,
            extra_file=args.exclude_file,
            extra_patterns=args.exclude or [],
            logger=logger,
        )
        analysis = analyze_project(proj_path, ignore=ignore, logger=logger, threads=int(cfg.get("threads", args.threads or 0)))
        options = SummaryOptions(
            output_path=output_path,
            max_files=int(cfg.get("summary_max_files", 200)),
            max_bytes_per_file=int(cfg.get("summary_max_bytes", 16 * 1024)),
        )
        write_project_summary(analysis, options, logger=logger)
        if output_path:
            logger.info(f"Summary written to {output_path}")
        return 0
    except OryonError as e:
        logger.error(f"Error: {e}")
        return 2
    finally:
        try:
            if 'checkout' in locals() and checkout and checkout.should_cleanup and not args.keep_tmp:
                import shutil
                shutil.rmtree(checkout.path, ignore_errors=True)
        except Exception:
            logger.warn("Warning: failed to cleanup temporary checkout directory")


def main(argv: list[str] | None = None) -> int:
    argv = argv or sys.argv[1:]

    parser = argparse.ArgumentParser(
        prog="oryon",
        description="Oryon – Universal Single-File Builder CLI",
    )

    parser.add_argument("--verbose", action="store_true", help="Enable verbose logging")
    subparsers = parser.add_subparsers(dest="command", required=True)

    build_parser = subparsers.add_parser("build", help="Analyze and build project as a single distributable file")
    _add_common_args(build_parser)

    summary_parser = subparsers.add_parser("summary", help="Generate a sanitized project summary/prompt")
    _add_common_args(summary_parser)

    clean_parser = subparsers.add_parser("clean", help="Remove Oryon temp/cache/artifacts in the project")
    clean_parser.add_argument("project", type=str, nargs="?", default=".", help="Path to project directory")
    clean_parser.add_argument("--deep", action="store_true", help="Remove all .oryon/* including artifacts and tmp")

    doctor_parser = subparsers.add_parser("doctor", help="Check toolchain prerequisites for this project")
    doctor_parser.add_argument("project", type=str, nargs="?", default=".", help="Path to project directory or Git URL")
    doctor_parser.add_argument("--verbose", action="store_true", help="Verbose output")

    version_parser = subparsers.add_parser("version", help="Show Oryon version")

    args = parser.parse_args(argv)
    # Top-level --log-file support
    log_file = None
    if hasattr(args, 'log_file'):
        log_file = args.log_file
    logger = Logger(level=LogLevel.DEBUG if args.verbose else LogLevel.INFO, log_file=log_file)

    if args.command == "build":
        return build_cmd(args, logger)
    elif args.command == "summary":
        return summary_cmd(args, logger)
    elif args.command == "clean":
        return clean_cmd(args, logger)
    elif args.command == "doctor":
        return doctor_cmd(args, logger)
    elif args.command == "version":
        print("oryon 0.1.0")
        return 0
    else:
        logger.error("Unknown command")
        return 2
def clean_cmd(args: argparse.Namespace, logger: Logger) -> int:
    root = Path(args.project).resolve()
    try:
        remove_oryon_dirs(root, deep=args.deep, logger=logger)
        logger.info(f"Cleaned .oryon files under {root}")
        return 0
    except Exception as e:
        logger.error(f"Clean failed: {e}")
        return 2


def doctor_cmd(args: argparse.Namespace, logger: Logger) -> int:
    project_input = args.project
    try:
        checkout = None
        proj_path = project_input
        if is_git_url(project_input):
            tmp_base = Path(".oryon") / "tmp"
            logger.info(f"Cloning repository: {project_input}")
            checkout = checkout_repo(project_input, base_tmp=tmp_base, logger=logger)
            proj_path = str(checkout.path)
        ignore = load_ignore_rules(proj_path, extra_file=None, extra_patterns=[], logger=logger)
        analysis = analyze_project(proj_path, ignore=ignore, logger=logger)
        report = check_prereqs(analysis, logger=logger)
        print(report)
        return 0
    except OryonError as e:
        logger.error(f"Error: {e}")
        return 2
    finally:
        try:
            if 'checkout' in locals() and checkout and checkout.should_cleanup:
                import shutil
                shutil.rmtree(checkout.path, ignore_errors=True)
        except Exception:
            logger.warn("Warning: failed to cleanup temporary checkout directory")
