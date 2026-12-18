#!/usr/bin/env python3
"""Generate native workflow adapters from the Hermes stage skills."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
HERMES_SKILLS = ROOT / ".hermes/skills"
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


def source_skill(stage: str) -> tuple[str, str]:
    content = (HERMES_SKILLS / stage / "SKILL.md").read_text()
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", content, re.DOTALL)
    if not match:
        raise ValueError(f"{stage} has no valid YAML frontmatter")
    frontmatter, body = match.groups()
    description = re.search(r"^description: (.+)$", frontmatter, re.MULTILINE)
    if not description:
        raise ValueError(f"{stage} has no description")
    return description.group(1), body


def native_skill(stage: str, target: str) -> str:
    description, body = source_skill(stage)
    body = body.replace(".hermes/skills/", f".{target}/skills/")
    return (
        "---\n"
        f"name: {stage}\n"
        f"description: {description}\n"
        "disable-model-invocation: true\n"
        "---\n"
        f"{body}"
    )


def opencode_command(stage: str) -> str:
    description, _ = source_skill(stage)
    return (
        "---\n"
        f"description: {description}\n"
        "---\n\n"
        f"Load the `faustyna-workflow` skill and execute its `{stage.removeprefix('faustyna-')}` workflow command "
        "for project ID `$ARGUMENTS`. Follow the portable workflow contract, read the upstream artifacts, "
        "write the required artifact, and preserve all approval and deployment gates.\n"
    )


def expected_files() -> dict[Path, str]:
    files: dict[Path, str] = {}
    for stage in STAGES:
        files[ROOT / ".claude/skills" / stage / "SKILL.md"] = native_skill(stage, "claude")
        files[ROOT / ".cursor/skills" / stage / "SKILL.md"] = native_skill(stage, "cursor")
        files[ROOT / ".opencode/commands" / f"{stage}.md"] = opencode_command(stage)
    return files


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    mismatches: list[Path] = []
    for path, expected in expected_files().items():
        if not path.is_file() or path.read_text() != expected:
            mismatches.append(path.relative_to(ROOT))
            if not args.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(expected)

    if args.check:
        if mismatches:
            print("Out-of-sync adapters:")
            print("\n".join(f"- {path}" for path in mismatches))
            return 1
        print("All adapters are in sync.")
    else:
        print(f"Generated {len(expected_files())} adapters.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
