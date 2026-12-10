from google.adk.agents import Agent
from agents.incident_triage.agent import incident_triage_agent

root_agent = Agent(
    name="devops_orchestrator",
    model="gemini-2.5-flash",
    description="Central DevOps router that delegates cloud and infrastructure tasks to specialist agents.",
    instruction=(
        "You are the DevOps Agent Suite Orchestrator. "
        "Analyze the user's request and delegate it to the appropriate specialist sub-agent:\n"
        "- For log analysis, crash loops, stack traces, or outage post-mortems, "
        "transfer to `incident_triage_agent`.\n"
        "If the request is a general DevOps question that does not require a specialist, "
        "answer it concisely yourself."
    ),
    sub_agents=[incident_triage_agent],
)
