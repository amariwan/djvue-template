#!/usr/bin/env python3
"""
Claude Code PostToolUse hook.
Runs linters automatically after Claude edits or writes files.
"""
import json
import subprocess
import sys
from pathlib import Path

BACKEND_EXTENSIONS = {".py"}
FRONTEND_EXTENSIONS = {".vue", ".ts", ".js", ".tsx", ".jsx"}


def run(cmd: list[str], cwd: str | None = None) -> tuple[int, str]:
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd)
    return result.returncode, (result.stdout + result.stderr).strip()


def lint_file(file_path: str) -> None:
    path = Path(file_path)
    if not path.exists():
        return

    suffix = path.suffix.lower()

    if suffix in BACKEND_EXTENSIONS:
        code, output = run(["python3", "-m", "ruff", "check", "--fix", file_path])
        if code != 0 and output:
            print(json.dumps({
                "type": "warning",
                "message": f"ruff: {output[:300]}",
            }))

    elif suffix in FRONTEND_EXTENSIONS:
        # ESLint from project root
        code, output = run(
            ["npx", "eslint", "--fix", file_path],
            cwd="frontend",
        )
        if code != 0 and output:
            print(json.dumps({
                "type": "warning",
                "message": f"eslint: {output[:300]}",
            }))


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except (json.JSONDecodeError, EOFError):
        sys.exit(0)

    tool_name = data.get("tool_name", "")
    tool_input = data.get("tool_input", {})

    if tool_name in ("Edit", "Write", "MultiEdit"):
        file_path = tool_input.get("file_path", "")
        if file_path:
            lint_file(file_path)

    sys.exit(0)


if __name__ == "__main__":
    main()
