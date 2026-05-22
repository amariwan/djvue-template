#!/usr/bin/env python3
"""
Claude Code PreToolUse hook.
Blocks forbidden git operations and enforces workflow rules.
"""
import json
import re
import shlex
import sys

BLOCKED_COMMAND_RE = re.compile(r'(?:(?:^|[;&|()])\s*)git\s+(commit|push)\b', re.IGNORECASE)
BLOCKED_REASON = (
    "Direct 'git commit' and 'git push' are forbidden in this project.\n"
    "Required workflow: /review → /pr\n"
    "  1. Run /review to check your changes against the quality checklist\n"
    "  2. Run /pr to run pre-flight checks and open a pull request\n"
    "Commits and pushes are done through the PR review workflow, not directly."
)


def main():
    try:
        data = json.load(sys.stdin)
    except (json.JSONDecodeError, EOFError):
        sys.exit(0)

    tool_name = data.get("tool_name", "")
    tool_input = data.get("tool_input", {})

    if tool_name == "Bash":
        command = tool_input.get("command", "")
        if should_block_git_command(command):
            print(json.dumps({
                "decision": "block",
                "reason": BLOCKED_REASON,
            }))
            sys.exit(0)

    sys.exit(0)


def should_block_git_command(command: str) -> bool:
    """Block real git commit/git push invocations, not incidental text."""
    if BLOCKED_COMMAND_RE.search(command):
        return True

    try:
        tokens = shlex.split(command)
    except ValueError:
        return False

    separators = {"&&", "||", ";", "|"}
    for index, token in enumerate(tokens):
        if token.lower() != "git":
            continue

        if index == 0 or tokens[index - 1] in separators:
            if index + 1 < len(tokens) and tokens[index + 1].lower() in {"commit", "push"}:
                return True

    return False


if __name__ == "__main__":
    main()
