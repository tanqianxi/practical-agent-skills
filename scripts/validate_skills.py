#!/usr/bin/env python3
"""Validate skill folders in this repository.

Checks every skills/*/SKILL.md for:
  - YAML frontmatter with `name` and `description`
  - frontmatter `name` matching the folder name
  - a Workflow section and a Guardrails section in the body

Zero dependencies. Usage: python3 scripts/validate_skills.py
Exit code 0 = all skills pass, 1 = at least one failure.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"


def parse_frontmatter(text):
    """Return a dict of frontmatter fields, or None if missing/invalid."""
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    fields = {}
    for line in text[3:end].splitlines():
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if match:
            fields[match.group(1)] = match.group(2).strip()
    return fields


def check_skill(folder):
    """Return a list of problems for one skill folder (empty = pass)."""
    problems = []
    skill_file = folder / "SKILL.md"
    if not skill_file.is_file():
        return ["SKILL.md not found"]
    text = skill_file.read_text(encoding="utf-8")

    fields = parse_frontmatter(text)
    if fields is None:
        problems.append("missing or invalid YAML frontmatter")
        fields = {}
    if not fields.get("name"):
        problems.append("frontmatter missing 'name'")
    elif fields["name"] != folder.name:
        problems.append(
            f"frontmatter name '{fields['name']}' != folder name '{folder.name}'"
        )
    if not fields.get("description"):
        problems.append("frontmatter missing 'description'")

    if not re.search(r"^##\s+Workflow\b", text, re.MULTILINE):
        problems.append("body missing '## Workflow' section")
    if not re.search(r"^##\s+Guardrails\b", text, re.MULTILINE):
        problems.append("body missing '## Guardrails' section")
    return problems


def main():
    if not SKILLS_DIR.is_dir():
        print(f"FAIL: skills directory not found: {SKILLS_DIR}")
        return 1
    folders = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    if not folders:
        print("FAIL: no skill folders found")
        return 1

    failures = 0
    for folder in folders:
        problems = check_skill(folder)
        if problems:
            failures += 1
            print(f"FAIL {folder.name}")
            for problem in problems:
                print(f"     - {problem}")
        else:
            print(f"PASS {folder.name}")

    print(f"\n{len(folders) - failures}/{len(folders)} skills passed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
