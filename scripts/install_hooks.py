"""Установка локального pre-commit hook."""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOOKS = ROOT / ".git" / "hooks"
HOOKS.mkdir(parents=True, exist_ok=True)
hook = HOOKS / "pre-commit"
content = """#!/bin/sh
set -e
echo 'Quality Gate: Ruff'
ruff check .
ruff format --check .
echo 'Quality Gate: pytest'
pytest
"""
hook.write_text(content, encoding="utf-8")
if os.name != "nt":
    hook.chmod(0o755)
print(f"Установлен hook: {hook}")
