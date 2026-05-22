from pathlib import Path

import pytest

TEMPLATE_DIR = Path(__file__).resolve().parents[1]

AI_TOOL_EXPECTED_FILES = {
    "all": {
        "CLAUDE.md",
        "AGENTS.md",
        ".claude",
        ".cursorrules",
        ".windsurfrules",
        ".github/copilot-instructions.md",
    },
    "claude-code": {
        "CLAUDE.md",
        ".claude",
        ".github/copilot-instructions.md",
    },
    "cursor": {".cursorrules"},
    "windsurf": {".windsurfrules"},
    "codex": {"AGENTS.md"},
}

ALL_AI_FILES = {
    "CLAUDE.md",
    "AGENTS.md",
    ".cursorrules",
    ".windsurfrules",
    ".github/copilot-instructions.md",
}


@pytest.mark.parametrize("ai_tool", list(AI_TOOL_EXPECTED_FILES))
def test_ai_tool_prunes_only_the_selected_tool_configs(cookies, ai_tool):
    result = cookies.bake(
        template=str(TEMPLATE_DIR),
        extra_context={
            "ai_tool": ai_tool,
            "ci_tool": "github",
        },
        no_input=True,
    )

    assert result.exit_code == 0
    assert result.exception is None

    expected = AI_TOOL_EXPECTED_FILES[ai_tool]
    for path in expected:
        assert result.project_path.joinpath(path).exists(), (
            f"Expected {path} to exist for ai_tool={ai_tool}"
        )

    for path in ALL_AI_FILES - expected:
        assert not result.project_path.joinpath(path).exists(), (
            f"Did not expect {path} for ai_tool={ai_tool}"
        )


def test_ci_tool_none_removes_github_dir_and_preserves_ai_tool_files(cookies):
    result = cookies.bake(
        template=str(TEMPLATE_DIR),
        extra_context={
            "ai_tool": "claude-code",
            "ci_tool": "none",
        },
        no_input=True,
    )

    assert result.exit_code == 0
    assert result.exception is None
    assert not result.project_path.joinpath(".github").exists()
    assert not result.project_path.joinpath(".gitlab-ci.yml").exists()
    assert result.project_path.joinpath(".claude").exists()
    assert result.project_path.joinpath("CLAUDE.md").exists()
    assert result.project_path.joinpath(".gitlab-ci.yml").exists() is False
    blocked_path = result.project_path.joinpath(
        ".github/copilot-instructions.md"
    )
    assert not blocked_path.exists()
