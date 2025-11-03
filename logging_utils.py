from __future__ import annotations

import sys
import datetime as _dt
from enum import IntEnum


class LogLevel(IntEnum):
    DEBUG = 10
    INFO = 20
    WARN = 30
    ERROR = 40


class Logger:
    def __init__(self, *, level: LogLevel = LogLevel.INFO, log_file: str | None = None) -> None:
        self.level = level
        self._log_path = log_file

    def _log(self, level: LogLevel, msg: str) -> None:
        if level < self.level:
            return
        ts = _dt.datetime.now().strftime("%H:%M:%S")
        level_name = {
            LogLevel.DEBUG: "DEBUG",
            LogLevel.INFO: "INFO",
            LogLevel.WARN: "WARN",
            LogLevel.ERROR: "ERROR",
        }[level]
        line = f"[{ts}] {level_name} | {msg}"
        stream = sys.stderr if level >= LogLevel.WARN else sys.stdout
        print(line, file=stream)
        if self._log_path:
            try:
                with open(self._log_path, "a", encoding="utf-8") as f:
                    f.write(line + "\n")
            except Exception:
                pass

    def debug(self, msg: str) -> None:
        self._log(LogLevel.DEBUG, msg)

    def info(self, msg: str) -> None:
        self._log(LogLevel.INFO, msg)

    def warn(self, msg: str) -> None:
        self._log(LogLevel.WARN, msg)

    def error(self, msg: str) -> None:
        self._log(LogLevel.ERROR, msg)
