from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
STAGES = (
    "faustyna-start",
    "faustyna-research",
    "faustyna-shape",
    "faustyna-design",
    "faustyna-stack",
    "faustyna-plan",
    "faustyna-bootstrap",
    "faustyna-implement",
    "faustyna-verify",
    "faustyna-deploy",
    "faustyna-autopilot",
    "faustyna-interview",
)


class CrossAgentAdapterTests(unittest.TestCase):
    def test_claude_and_cursor_receive_every_slash_skill(self):
        for agent_dir in (".claude/skills", ".cursor/skills"):
            for stage in STAGES:
                skill = ROOT / agent_dir / stage / "SKILL.md"
                self.assertTrue(skill.is_file(), skill)
                content = skill.read_text()
                self.assertIn(f"name: {stage}", content)
                self.assertIn("description:", content)
                self.assertNotIn("allowed-tools:", content)

    def test_opencode_receives_every_slash_command(self):
        for stage in STAGES:
            command = ROOT / ".opencode/commands" / f"{stage}.md"
            self.assertTrue(command.is_file(), command)
            content = command.read_text()
            self.assertIn("faustyna-workflow", content)
            self.assertIn("$ARGUMENTS", content)

    def test_readme_documents_native_installation_paths(self):
        content = (ROOT / "README.md").read_text()

        for path in (
            ".hermes/skills",
            ".claude/skills",
            ".opencode/commands",
            ".cursor/skills",
            ".agents/skills/faustyna-workflow",
        ):
            self.assertIn(path, content)

        self.assertIn(
            "npx skills add faustyna77/faustyna_workflow_v3",
            content,
        )
        self.assertIn("--agent hermes-agent", content)
        self.assertIn("--skill 'faustyna-*'", content)

    def test_generated_adapters_are_in_sync(self):
        result = subprocess.run(
            [sys.executable, "scripts/sync-agent-adapters.py", "--check"],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
