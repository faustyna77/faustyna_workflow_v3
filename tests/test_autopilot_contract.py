from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class AutopilotContractTests(unittest.TestCase):
    def test_portable_skill_defines_brief_first_autopilot(self):
        content = (ROOT / ".agents/skills/faustyna-workflow/SKILL.md").read_text()

        self.assertIn("workflow-input.md", content)
        self.assertIn("autopilot", content)
        self.assertIn("bootstrap", content)
        self.assertIn("implement", content)
        self.assertIn("deploy", content)

    def test_hermes_adapter_requires_a_source_file_and_preserves_gates(self):
        content = (ROOT / ".hermes/skills/faustyna-autopilot/SKILL.md").read_text()

        self.assertIn("workflow-input.md", content)
        self.assertIn("AskUserQuestion", content)
        self.assertIn("bootstrap", content)
        self.assertIn("implement", content)
        self.assertIn("deploy", content)
        self.assertIn("Nie zgaduj", content)

    def test_readme_explains_autopilot_usage(self):
        content = (ROOT / "README.md").read_text()

        self.assertIn("Use the faustyna-autopilot skill", content)
        self.assertIn("workflow-input.md", content)
        self.assertIn("## Complete `workflow-input.md` contract", content)
        self.assertIn("## Source", content)
        self.assertIn("## Product and user", content)
        self.assertIn("## MVP", content)
        self.assertIn("## Design", content)
        self.assertIn("## Technical foundation", content)
        self.assertIn("## Autopilot scope", content)
        self.assertIn("## Execution authorization", content)
        self.assertIn("complete for the requested scope", content)


if __name__ == "__main__":
    unittest.main()
