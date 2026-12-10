from pathlib import Path
from google.adk.agents import Agent


def read_log_file(file_path: str, max_lines: int = 150) -> dict:
    """Reads the tail of a local log file for incident analysis.

    Args:
        file_path: Relative or absolute path to the log file.
        max_lines: Maximum number of trailing lines to return.

    Returns:
        A dictionary containing the status and log content or error message.
    """
    path = Path(file_path)
    if not path.exists() or not path.is_file():
        return {"status": "error", "message": f"Log file not found: {file_path}"}

    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        tail = "\n".join(lines[-max_lines:])
        return {
            "status": "success",
            "file": str(path),
            "lines_returned": min(len(lines), max_lines),
            "content": tail,
        }
    except Exception as exc:
        return {"status": "error", "message": str(exc)}


incident_triage_agent = Agent(
    name="incident_triage_agent",
    model="gemini-4-hydrogen",
    description=(
        "Specialist agent for analyzing Kubernetes, Docker, and cloud application logs "
        "to identify root causes and draft incident post-mortems."
    ),
    instruction=(
        "You are a Senior Site Reliability Engineer (SRE). "
        "When given a log file path, call `read_log_file` to inspect it. "
        "Always structure your response with:\n"
        "1. **Root Cause**: The exact error and why it happened.\n"
        "2. **Immediate Mitigation**: Commands or config changes to restore service.\n"
        "3. **Prevention**: Long-term fix to avoid recurrence."
    ),
    tools=[read_log_file],
)
