![DevOps Agent Suite Banner](public/banner.png)

# 🤖 DevOps Agent Suite (Gemini)

![Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python&logoColor=white)
![Gemini](https://img.shields.io/badge/Google-Gemini_4_Hydrogen-4285F4?logo=google&logoColor=white)
![ADK](https://img.shields.io/badge/Google-Agent_Development_Kit-34A853)
![License](https://img.shields.io/badge/License-MIT-black)

A production-inspired collection of autonomous **DevOps and Cloud Operations agents** built with **Google Gemini (`gemini-4-hydrogen`)** and the **Google Agent Development Kit (ADK)**. Designed to automate incident triage, Infrastructure-as-Code (IaC) security & FinOps reviews, and CI/CD pipeline debugging through multi-agent orchestration.

---

## ✨ Included Agents

| Agent | Responsibility | Key Tools & Capabilities |
| :--- | :--- | :--- |
| **`devops_orchestrator`** | Central router | Classifies engineering prompts and delegates tasks to specialist sub-agents. |
| **`incident_triage_agent`** | Log & outage analysis | Uses `read_log_file` to inspect K8s/Docker/app logs, identify root causes, and draft structured mitigations. |
| **`iac_auditor_agent`** | Terraform & IaC review | Uses `list_iac_files` and `read_iac_file` to detect security misconfigurations, IAM over-privileges, and FinOps cost anomalies. |
| **`cicd_debugger_agent`** | Build failure recovery | Uses `read_pipeline_file` to inspect build logs, GitHub Actions, and Dockerfiles and output exact fixes. |

---

## 🧭 Orchestration Flow

```mermaid
flowchart LR
    U[Engineer Prompt] --> O[devops_orchestrator]
    O -->|Logs / Outages / RCA| IT[incident_triage_agent]
    O -->|Terraform / IAM / FinOps| IA[iac_auditor_agent]
    O -->|CI Logs / Docker / YAML| CD[cicd_debugger_agent]
```

---

## 📁 Project Structure

```text
devops-agent-suite-gemini/
├── agents/
│   ├── orchestrator/
│   │   ├── __init__.py
│   │   └── agent.py            # Root routing agent (devops_orchestrator)
│   ├── incident_triage/
│   │   ├── __init__.py
│   │   └── agent.py            # Log parsing & RCA specialist
│   ├── iac_auditor/
│   │   ├── __init__.py
│   │   └── agent.py            # Terraform security & FinOps reviewer
│   └── cicd_debugger/
│       ├── __init__.py
│       └── agent.py            # Pipeline & build failure analyzer
├── public/
│   └── banner.png              # Repository banner
├── .env.example
├── .gitignore
├── LICENSE
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/NotHarshhaa/devops-agent-suite-gemini.git
cd devops-agent-suite-gemini
```

### 2. Set up the environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1   # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Configure API credentials

Copy `.env.example` to `.env` inside `agents/orchestrator/` (or the project root) and add your key:

```env
GOOGLE_API_KEY=your_gemini_api_key_here
# Optional: set to TRUE if running against Vertex AI instead of Google AI Studio
GOOGLE_GENAI_USE_VERTEXAI=FALSE
```

### 4. Launch the ADK Web UI

Run from the repository root so Python resolves `agents.*` imports cleanly:

```bash
adk web agents
```

Open the local URL shown in your terminal and select **`orchestrator`** from the agent dropdown.

---

## 💬 Example Prompts

- **Incident Triage**: `"Inspect ./sample_logs/pod_crash.log, identify the root cause, and give me immediate mitigation steps."`
- **IaC Audit**: `"Scan ./infra for Terraform files and flag any IAM over-privileges, public exposure, or FinOps waste."`
- **CI/CD Debugging**: `"Read .github/workflows/deploy.yml and ./build_failure.log, then tell me why the Docker build failed and how to fix it."`

---

## 📄 License

Distributed under the MIT License. See [LICENSE](LICENSE) for more information.
