from __future__ import annotations

import os
from pathlib import Path

from command_runner import which
from exec_runner import run_tool, ContainerOptions
from tooling_info import collect_tool_versions
import zipfile
from error_types import BuildFailedError
from logging_utils import Logger
from models import ProjectAnalysis, BuildOptions, BuildResult, Language


class JavaAdapter:
    name = "java-fatjar"

    def can_handle(self, analysis: ProjectAnalysis) -> bool:
        return Language.JAVA in analysis.languages

    def build(self, analysis: ProjectAnalysis, options: BuildOptions, *, logger: Logger) -> BuildResult:
        project_root = analysis.root_dir
        out = options.output_path or (project_root / (project_root.name + ".jar"))
        out.parent.mkdir(parents=True, exist_ok=True)

        # Prefer Maven Shade: mvn -q -DskipTests package
        pom = project_root / "pom.xml"
        gradle = project_root / "build.gradle"
        gradlekts = project_root / "build.gradle.kts"

        if pom.exists() and which("mvn"):
            co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
            mvn_args = ["mvn", "-q"]
            if options.extra.get("java_maven_skip_tests", True):
                mvn_args.append("-DskipTests")
            mvn_args.append("package")
            run_tool(mvn_args, cwd=project_root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
            # Find the shaded jar under target
            target_dir = project_root / "target"
            jars = sorted(target_dir.glob("*.jar"), key=lambda p: p.stat().st_mtime, reverse=True)
            if not jars:
                raise BuildFailedError("No JAR produced by Maven build; ensure Shade plugin is configured")
            chosen = jars[0]
            if out.exists():
                out.unlink(missing_ok=True)  # type: ignore[attr-defined]
            chosen.replace(out)
            versions = collect_tool_versions([["java", "-version"], ["mvn", "-v"]], cwd=project_root, timeout=options.timeout_seconds, container=co, logger=logger)
            return BuildResult(output_file=out, adapter_name=self.name + ":maven", tool_versions=versions)

        if (gradle.exists() or gradlekts.exists()) and which("gradle"):
            co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
            task = str(options.extra.get("java_gradle_task", "shadowJar"))
            run_tool(["gradle", task], cwd=project_root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
            build_libs = project_root / "build" / "libs"
            jars = sorted(build_libs.glob("*all.jar")) or sorted(build_libs.glob("*.jar"))
            if not jars:
                raise BuildFailedError("No JAR produced by Gradle build; ensure shadowJar is configured")
            chosen = jars[0]
            if out.exists():
                out.unlink(missing_ok=True)  # type: ignore[attr-defined]
            chosen.replace(out)
            versions = collect_tool_versions([["java", "-version"], ["gradle", "-v"]], cwd=project_root, timeout=options.timeout_seconds, container=co, logger=logger)
            # Optional ProGuard shrink if configured
            pro_cfg = options.extra.get("java_proguard_config")
            if pro_cfg and which("proguard"):
                run_tool(["proguard", f"@{pro_cfg}"], cwd=project_root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
                out_override = options.extra.get("java_proguard_out")
                if out_override:
                    p = Path(out_override)
                    if p.exists():
                        out = p
            elif options.extra.get("java_proguard_auto") and which("proguard") and options.extra.get("java_proguard_libraryjars"):
                # Try to infer Main-Class from manifest and generate a minimal proguard config
                main_class = None
                try:
                    with zipfile.ZipFile(out, 'r') as zf:
                        with zf.open('META-INF/MANIFEST.MF') as mf:
                            text = mf.read().decode('utf-8', errors='ignore')
                            for line in text.splitlines():
                                if line.strip().startswith('Main-Class:'):
                                    main_class = line.split(':', 1)[1].strip()
                                    break
                except Exception:
                    pass
                if main_class:
                    cfg_path = project_root / '.oryon' / 'proguard-auto.pro'
                    cfg_path.parent.mkdir(parents=True, exist_ok=True)
                    out_shrunk = out.with_suffix('.min.jar')
                    libs = options.extra.get('java_proguard_libraryjars')
                    cfg = f"""
-injars {out}
-outjars {out_shrunk}
-libraryjars {libs}
-dontoptimize
-dontobfuscate
-dontnote
-dontwarn
-keep class {main_class} {{ public static void main(java.lang.String[]); }}
""".strip()
                    cfg_path.write_text(cfg, encoding='utf-8')
                    run_tool(["proguard", f"@{cfg_path}"], cwd=project_root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
                    if out_shrunk.exists():
                        out = out_shrunk
            return BuildResult(output_file=out, adapter_name=self.name + ":gradle", tool_versions=versions)

        raise BuildFailedError("Neither Maven nor Gradle build detected/available for Java project")
