from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class InterviewWorkflowContractTests(unittest.TestCase):
    def test_interview_skill_generates_complete_markdown_input_and_handoffs(self):
        content = (ROOT / ".hermes/skills/faustyna-interview/SKILL.md").read_text()

        self.assertIn("workflow-input.md", content)
        self.assertIn("complete", content)
        self.assertIn("through-deploy", content)
        self.assertIn("faustyna-autopilot", content)
        self.assertIn("bootstrap", content)
        self.assertIn("implement", content)
        self.assertIn("deploy", content)
        self.assertIn("current conversation", content)

    def test_test_deployment_authorization_is_explicit_and_bounded(self):
        template = (ROOT / "context/templates/workflow-input.md").read_text()
        autopilot = (ROOT / ".hermes/skills/faustyna-autopilot/SKILL.md").read_text()

        for field in (
            "deployment_environment",
            "auto_deploy",
            "deployment_provider",
            "deployment_project",
            "deployment_branch",
            "deployment_region",
            "deployment_cost_limit",
            "expected_deployment_url",
            "on_deployment_mismatch",
        ):
            self.assertIn(field, template)

        self.assertIn("test or staging", autopilot)
        self.assertIn("exactly", autopilot)
        self.assertIn("production", autopilot)
        self.assertIn("current confirmation", autopilot)

    def test_portable_contract_recognizes_interview_orchestration(self):
        content = (ROOT / ".agents/skills/faustyna-workflow/SKILL.md").read_text()

        self.assertIn("interview", content)
        self.assertIn("workflow-input.md", content)
        self.assertIn("autopilot", content)

    def test_readme_documents_single_skill_entrypoint(self):
        content = (ROOT / "README.md").read_text()

        self.assertIn("Use the faustyna-interview skill", content)
        self.assertIn("single entry point", content)
        self.assertIn("workflow-input.md", content)
        self.assertIn("## Quick start — one command", content)
        self.assertIn("## Manual installation in an existing project", content)
        self.assertIn(".hermes/skills", content)
        self.assertIn(".agents/skills/faustyna-workflow", content)
        self.assertIn("context/templates/workflow-input.md", content)


if __name__ == "__main__":
    unittest.main()
