Oryon Containerized Builds
==========================

Run builds in isolated containers for stronger security and reproducibility.

General Usage
- Enable: `--containerize --container-engine docker --container-image <image>`
- Network: `--container-network none|bridge|host` (default: `none`)
- Volumes: Oryon mounts the project at `/workspace` and sets that as working dir.

Suggested Images
- Python (PyInstaller):
  - Base: `python:3.12-slim`
  - Layers: `apt-get update && apt-get install -y build-essential patchelf && pip install --no-cache-dir pyinstaller`
- Node/JS (esbuild):
  - Base: `node:20-alpine`
  - Layers: `npm i -g esbuild` (or include Bun: `curl -fsSL https://bun.sh/install | bash`)
- Java (Maven/Gradle):
  - Base: `maven:3.9-eclipse-temurin-21` or `gradle:8.10-jdk21`
  - Optional shrinker: add ProGuard to PATH as needed.
- .NET:
  - Base: `mcr.microsoft.com/dotnet/sdk:8.0`
  - Optional: set RID via `--target` (e.g., `linux-x64`).
- Go:
  - Base: `golang:1.22-alpine`
- Rust:
  - Base: `rust:1.80-slim`
- C/C++:
  - Base: `debian:stable-slim`
  - Layers: `apt-get update && apt-get install -y cmake make gcc g++ clang`

Example Dockerfiles
- Python + PyInstaller
```
FROM python:3.12-slim
RUN apt-get update && apt-get install -y build-essential patchelf \
    && pip install --no-cache-dir pyinstaller \
    && rm -rf /var/lib/apt/lists/*
```

- Node + esbuild
```
FROM node:20-alpine
RUN npm i -g esbuild
```

- Java + Maven
```
FROM maven:3.9-eclipse-temurin-21
```

- .NET SDK
```
FROM mcr.microsoft.com/dotnet/sdk:8.0
```

- Go
```
FROM golang:1.22-alpine
```

- Rust
```
FROM rust:1.80-slim
```

- C/C++
```
FROM debian:stable-slim
RUN apt-get update && apt-get install -y cmake make gcc g++ clang && rm -rf /var/lib/apt/lists/*
```

Tips
- Keep images minimal; cache dependencies where possible.
- Use `--container-network none` for safest builds; switch to `bridge` if the toolchain requires network.
- Pin versions for reproducibility.
