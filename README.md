# 🤖 DevOps Agent Suite (Gemini)

![Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python&logoColor=white)
![Gemini](https://img.shields.io/badge/Google-Gemini_API-4285F4?logo=google&logoColor=white)
![ADK](https://img.shields.io/badge/Google-Agent_Development_Kit-34A853)
![License](https://img.shields.io/badge/License-MIT-black)

A production-inspired collection of autonomous **DevOps and Cloud Operations agents** built with **Google Gemini** and the **Google Agent Development Kit (ADK)**. Designed to automate incident triage, Infrastructure-as-Code (IaC) security reviews, and CI/CD debugging through multi-agent orchestration.

---

## ✨ Included Agents

| Agent | Responsibility | Key Capabilities |
| :--- | :--- | :--- |
| **Orchestrator Agent** | Central router | Classifies engineering prompts and delegates tasks to specialist sub-agents. |
| **Incident Triage Agent** | Log & outage analysis | Parses K8s/Cloud logs, identifies root causes, and drafts structured post-mortems. |
| **IaC Auditor Agent** | Terraform review | Detects security misconfigurations, IAM over-privileges, and cost anomalies. |
| **CI/CD Debugger Agent** | Build failure recovery | Analyzes failed pipeline logs and outputs exact config or dependency fixes. |

---

## 📁 Project Structure

```text
devops-agent-suite-gemini/
├── agents/
│   ├── orchestrator/
│   │   ├── __init__.py
│   │   └── agent.py        # Root routing agent
│   ├── incident_triage/
│   │   ├── __init__.py
│   │   └── agent.py        # Log parsing & RCA specialist
│   ├── iac_auditor/        # Terraform security & FinOps reviewer
│   └── cicd_debugger/      # Pipeline failure analyzer
├── sample_logs/            # Test logs for local runs
├── .env.example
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

Copy `.env.example` to `.env` inside `agents/orchestrator/` (or project root) and add your key:

```env
GOOGLE_API_KEY=your_gemini_api_key_here
```

### 4. Launch the ADK Web UI

```bash
adk web agents
```

Open the local URL shown in your terminal and select **`orchestrator`** from the agent dropdown.

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.
