Oryon – Universal Single‑File Builder CLI
========================================

Purpose
- Analyze multi‑file projects and package them into a single distributable file with language‑specific toolchains.
- Generate a safe, sanitized project summary (prompt) for documentation or LLM input.

Key Features
- Automatic project analysis: language(s), dependency hints, entrypoints
- Language adapters: Python (PyInstaller), JS/TS (esbuild/bun/npx), Java (Maven/Gradle), .NET (single‑file publish), Go (go build), Rust (cargo), C/C++ (CMake/Makefile/single‑file)
- Secure summary generation: ignores secrets and binaries, redacts common secrets
- Cross‑platform CLI with verbose logs and dry‑run mode

Quick Start
- Run without installation: `python3 main.py --help`
- Generate summary: `python3 main.py summary /path/to/project_or_git_url -o summary.md --verbose`
- Build single file: `python3 main.py build /path/to/project_or_git_url -o out/file --accept-risk`

CLI
- Global options (per command):
  - `-o, --output <path>`: Output file path (summary/build)
  - `--target <rid>`: Target runtime (e.g., `win-x64`) for .NET; or general hint
  - `--platform <name>` and `--arch <name>`: Additional build hints (adapter‑specific)
  - `--exclude-file <path>`: Extra ignore patterns file (gitignore syntax‑like)
  - `--exclude <glob>`: Extra exclude glob (repeatable)
  - `--include <glob>`: Force-include glob (repeatable)
  - `--config <path>`: Config file `oryon.yml|yaml|json`
  - `--threads <n>`: Thread count for analysis (0=auto)
  - `--entry <file>`: Explicit entrypoint (adapter‑specific)
  - `--verbose`: Verbose logs
  - `--dry-run`: Analyze and plan, do not build (build only)
  - `--timeout <seconds>`: Per‑tool timeout (default 1800)
  - `--log-file <path>`: Write logs to a file
  - `--accept-risk`: Acknowledge external toolchains may run project scripts/plugins
- Container mode: `--containerize --container-engine docker|podman --container-image <image> [--container-network none|bridge|host]`
- Build manifest: `--manifest-out path/to/manifest.json`
  - Dependency report: `--deps-out path/to/deps.json`
  - Multi-adapter build: `--multi [--output-dir .oryon/artifacts]`
  - Env sanitization: `--no-sanitize-env` to disable (default: sanitized)
  - SBOM (CycloneDX): `--sbom-out path/to/sbom.json`
  - SPDX SBOM: `--spdx-out path/to/spdx.json`
  - Build cache: `--use-cache` to skip if inputs/options unchanged
  - Checksums: `--write-checksum-files` to write `<artifact>.sha256`

Language Adapters & Prerequisites
- Python: requires `pyinstaller` in PATH. Entry heuristics: `__main__.py`, single `.py`, or `main.py`.
- JS/TS: prefers `esbuild`, falls back to `bun build` or `npx esbuild`. Entry: `package.json` main/module/exports, or `src/index.(ts|js)`, else first `.ts`/`.js`.
- Java: `mvn` (Shade) or `gradle` (`shadowJar`) must be available. Output copied to `-o` path.
- .NET: requires `dotnet`. Publishes single file in Release, copies largest produced file.
- Go: requires `go`. Runs `go build -o <output>`.
- Rust: requires `cargo`. Runs `cargo build --release` (and `--target` if given), copies the produced binary.
- C/C++: prefers `cmake` (out of source build), else `make`, else single‑file compile via `gcc/g++/clang++`.

Security & Privacy
- Excludes common secret files by default: `.env`, `*.pem`, `*.key`, `*secret*`, `id_rsa`, etc.
- Honors `.gitignore`, `.oryonignore`, `.bundleignore`, and optional `.secignore` for summary/build input scope.
- Redacts high‑risk patterns in summaries (private keys, API keys, passwords).
- Skips binaries and large assets; reads limited snippets for summaries.

Project Layout
- `main.py`: CLI entry and command dispatch
- `core_analyzer.py`: project scan and language detection
- `bundler_engine.py`: adapter orchestration
- `language_adapters/`: per‑language builders
- `prompt_writer.py`: summary/prompt generator
- `ignore_rules.py` + `fs_utils.py`: secure walking and ignore handling
- `command_runner.py`: safe subprocess execution with timeouts

Notes
- Building requires the respective toolchains in PATH (or use container mode below); errors are explicit and actionable.
- Git URLs supported (shallow clone to `.oryon/tmp`).
- No external Python dependencies are required for the CLI itself.

Artifacts & Manifest
- Manifest JSON includes artifact list (path, size, sha256), adapter names, tool versions, and system metadata.
- Dependencies JSON is a best‑effort extraction from common files (requirements.txt, package.json, pom.xml, .csproj, go.mod, Cargo.lock, etc.).
 - SBOM (CycloneDX) JSON lists third‑party components across ecosystems (best‑effort).
 - Optional ProGuard shrink: set in config `java_proguard_config` or enable `java_proguard_auto` with `java_proguard_libraryjars`.

Containerized Builds
- Add `--containerize --container-engine docker --container-image <image>` to run adapters inside a container.
- `--container-network none|bridge|host` controls network (default: none).
- Example: `python3 main.py build https://github.com/user/proj.git -o out/app --containerize --container-image myorg/oryon-build:latest --accept-risk`

Config File
- Optional `oryon.yml`/`oryon.yaml`/`oryon.json` in project root or `--config <path>`.
- Supported keys: 
  - General: `target`, `platform`, `arch`, `timeout`, `threads`, `entry`, `use_cache`
  - Container: `containerize`, `container_engine`, `container_image`, `container_network`
  - Outputs: `manifest_out`, `artifact_template`
  - Ignore: `exclude` (list), `include` (list)
  - Summary: `summary_max_files`, `summary_max_bytes`
  - Java shrink: `java_proguard_config`, `java_proguard_auto`, `java_proguard_libraryjars`, `java_gradle_task`, `java_maven_skip_tests`
  - .NET publish: `dotnet_trim`, `dotnet_self_contained`
  - Profiles: `profiles: { <name>: { ...overrides... } }` (use via `--profile <name>`)
- CLI flags override config values.
