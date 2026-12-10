import tempfile
import unittest
from pathlib import Path

from agents.cicd_debugger.agent import cicd_debugger_agent, read_pipeline_file
from agents.iac_auditor.agent import iac_auditor_agent, list_iac_files, read_iac_file
from agents.incident_triage.agent import incident_triage_agent, read_log_file
from agents.orchestrator.agent import root_agent


class TestAgentWiring(unittest.TestCase):
    def test_orchestrator_sub_agents(self):
        self.assertEqual(root_agent.name, "devops_orchestrator")
        self.assertEqual(root_agent.model, "gemini-4-hydrogen")
        sub_names = {a.name for a in root_agent.sub_agents}
        self.assertEqual(
            sub_names,
            {"incident_triage_agent", "iac_auditor_agent", "cicd_debugger_agent"},
        )

    def test_specialist_models_and_tools(self):
        self.assertEqual(incident_triage_agent.model, "gemini-4-hydrogen")
        self.assertIn(read_log_file, incident_triage_agent.tools)

        self.assertEqual(iac_auditor_agent.model, "gemini-4-hydrogen")
        self.assertIn(list_iac_files, iac_auditor_agent.tools)
        self.assertIn(read_iac_file, iac_auditor_agent.tools)

        self.assertEqual(cicd_debugger_agent.model, "gemini-4-hydrogen")
        self.assertIn(read_pipeline_file, cicd_debugger_agent.tools)


class TestAgentTools(unittest.TestCase):
    def test_read_log_file_tail_and_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            log_path = Path(tmp) / "app.log"
            log_path.write_text("\n".join(f"line {i}" for i in range(1, 11)), encoding="utf-8")

            res = read_log_file(str(log_path), max_lines=3)
            self.assertEqual(res["status"], "success")
            self.assertEqual(res["lines_returned"], 3)
            self.assertEqual(res["content"], "line 8\nline 9\nline 10")

            missing = read_log_file(str(Path(tmp) / "nope.log"))
            self.assertEqual(missing["status"], "error")

    def test_list_and_read_iac_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "main.tf").write_text("line1\nline2\nline3\n", encoding="utf-8")
            (root / "notes.txt").write_text("ignore me", encoding="utf-8")
            ignored = root / ".terraform"
            ignored.mkdir()
            (ignored / "provider.tf").write_text("ignored", encoding="utf-8")

            listed = list_iac_files(str(root))
            self.assertEqual(listed["status"], "success")
            self.assertEqual(listed["count"], 1)
            self.assertTrue(listed["files"][0].endswith("main.tf"))

            content = read_iac_file(str(root / "main.tf"), max_lines=2)
            self.assertEqual(content["status"], "success")
            self.assertEqual(content["total_lines"], 3)
            self.assertEqual(content["lines_returned"], 2)
            self.assertEqual(content["content"], "line1\nline2")

            self.assertEqual(list_iac_files(str(root / "missing"))["status"], "error")
            self.assertEqual(read_iac_file(str(root / "missing.tf"))["status"], "error")

    def test_read_pipeline_file_head_and_tail(self):
        with tempfile.TemporaryDirectory() as tmp:
            pipe_path = Path(tmp) / "build.log"
            pipe_path.write_text("step1\nstep2\nstep3\nstep4", encoding="utf-8")

            tail = read_pipeline_file(str(pipe_path), max_lines=2, from_end=True)
            self.assertEqual(tail["status"], "success")
            self.assertEqual(tail["content"], "step3\nstep4")

            head = read_pipeline_file(str(pipe_path), max_lines=2, from_end=False)
            self.assertEqual(head["status"], "success")
            self.assertEqual(head["content"], "step1\nstep2")

            self.assertEqual(read_pipeline_file(str(Path(tmp) / "missing.yml"))["status"], "error")


if __name__ == "__main__":
    unittest.main()
