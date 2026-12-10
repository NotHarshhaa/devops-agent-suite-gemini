from pathlib import Path
from google.adk.agents import Agent

_IAC_EXTENSIONS = {".tf", ".tfvars", ".hcl", ".yaml", ".yml"}
_IGNORED_DIRS = {".git", ".terraform", ".venv", "node_modules"}


def list_iac_files(directory: str = ".") -> dict:
    """Lists Infrastructure-as-Code files in a directory for auditing.

    Args:
        directory: Relative or absolute path to the directory to scan.

    Returns:
        A dictionary containing the status and list of discovered IaC file paths.
    """
    root = Path(directory)
    if not root.exists() or not root.is_dir():
        return {"status": "error", "message": f"Directory not found: {directory}"}

    try:
        files = [
            str(p)
            for p in sorted(root.rglob("*"))
            if p.is_file()
            and p.suffix.lower() in _IAC_EXTENSIONS
            and not any(part in _IGNORED_DIRS for part in p.parts)
        ]
        return {"status": "success", "directory": str(root), "count": len(files), "files": files}
    except Exception as exc:
        return {"status": "error", "message": str(exc)}


def read_iac_file(file_path: str, max_lines: int = 300) -> dict:
    """Reads an Infrastructure-as-Code file (e.g., Terraform .tf) for security and FinOps review.

    Args:
        file_path: Relative or absolute path to the IaC file.
        max_lines: Maximum number of lines to return from the start of the file.

    Returns:
        A dictionary containing the status and file content or error message.
    """
    path = Path(file_path)
    if not path.exists() or not path.is_file():
        return {"status": "error", "message": f"IaC file not found: {file_path}"}

    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        head = "\n".join(lines[:max_lines])
        return {
            "status": "success",
            "file": str(path),
            "total_lines": len(lines),
            "lines_returned": min(len(lines), max_lines),
            "content": head,
        }
    except Exception as exc:
        return {"status": "error", "message": str(exc)}


iac_auditor_agent = Agent(
    name="iac_auditor_agent",
    model="gemini-4-hydrogen",
    description=(
        "Specialist agent for auditing Terraform and Infrastructure-as-Code files for "
        "security misconfigurations, IAM over-privileges, and FinOps cost anomalies."
    ),
    instruction=(
        "You are a Principal Cloud Security & FinOps Engineer. "
        "When given a Terraform or IaC file path, call `read_iac_file` to inspect it. "
        "When given a directory, call `list_iac_files` first, then inspect relevant files. "
        "Always structure your response with:\n"
        "1. **Security & IAM Findings**: Severity (Critical/High/Medium/Low), resource, and risk.\n"
        "2. **FinOps & Cost Anomalies**: Oversized instances, missing lifecycle policies, or waste.\n"
        "3. **Recommended Fix**: Exact, copy-pasteable HCL/Terraform changes."
    ),
    tools=[list_iac_files, read_iac_file],
)
