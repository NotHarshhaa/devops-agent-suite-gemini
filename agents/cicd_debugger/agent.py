from pathlib import Path
from google.adk.agents import Agent


def read_pipeline_file(file_path: str, max_lines: int = 200, from_end: bool = True) -> dict:
    """Reads a CI/CD pipeline log or configuration file for failure analysis.

    Args:
        file_path: Relative or absolute path to the pipeline log or config file.
        max_lines: Maximum number of lines to return.
        from_end: If True, reads trailing lines (best for build logs); if False, reads from start (best for configs).

    Returns:
        A dictionary containing the status and file content or error message.
    """
    path = Path(file_path)
    if not path.exists() or not path.is_file():
        return {"status": "error", "message": f"Pipeline file not found: {file_path}"}

    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        selected = lines[-max_lines:] if from_end else lines[:max_lines]
        return {
            "status": "success",
            "file": str(path),
            "total_lines": len(lines),
            "lines_returned": len(selected),
            "content": "\n".join(selected),
        }
    except Exception as exc:
        return {"status": "error", "message": str(exc)}


cicd_debugger_agent = Agent(
    name="cicd_debugger_agent",
    model="gemini-4-hydrogen",
    description=(
        "Specialist agent for analyzing failed CI/CD pipeline logs, GitHub Actions workflows, "
        "Dockerfiles, and build configs to output exact dependency or configuration fixes."
    ),
    instruction=(
        "You are a Staff DevOps & Build Release Engineer. "
        "When given a failed pipeline log, call `read_pipeline_file` (with `from_end=True`). "
        "When given a workflow YAML, Dockerfile, or manifest, call `read_pipeline_file` with `from_end=False`. "
        "Always structure your response with:\n"
        "1. **Failure Summary**: The exact failing step, command, or exit code.\n"
        "2. **Root Cause**: Why the build, test, or deployment failed.\n"
        "3. **Exact Fix**: Copy-pasteable YAML, Dockerfile, or dependency changes."
    ),
    tools=[read_pipeline_file],
)
