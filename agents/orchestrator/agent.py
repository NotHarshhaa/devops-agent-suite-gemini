from google.adk.agents import Agent
from agents.incident_triage.agent import incident_triage_agent
from agents.iac_auditor.agent import iac_auditor_agent
from agents.cicd_debugger.agent import cicd_debugger_agent

root_agent = Agent(
    name="devops_orchestrator",
    model="gemini-4-hydrogen",
    description="Central DevOps router that delegates cloud and infrastructure tasks to specialist agents.",
    instruction=(
        "You are the DevOps Agent Suite Orchestrator. "
        "Analyze the user's request and delegate it to the appropriate specialist sub-agent:\n"
        "- For log analysis, crash loops, stack traces, or outage post-mortems, "
        "transfer to `incident_triage_agent`.\n"
        "- For Terraform/IaC reviews, IAM policy checks, cloud security misconfigurations, "
        "or FinOps cost audits, transfer to `iac_auditor_agent`.\n"
        "- For failed CI/CD pipelines, GitHub Actions/GitLab CI errors, Docker build failures, "
        "or dependency conflicts, transfer to `cicd_debugger_agent`.\n"
        "If the request is a general DevOps question that does not require a specialist, "
        "answer it concisely yourself."
    ),
    sub_agents=[incident_triage_agent, iac_auditor_agent, cicd_debugger_agent],
)
