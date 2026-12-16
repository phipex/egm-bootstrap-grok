#!/usr/bin/env python3
"""Check the egm-bootstrap-grok package layout."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_SKILL_LINES = 500
NAME_RE = re.compile(r"^[a-z0-9]+(?:[.-][a-z0-9]+)*$")
VERSION_RE = re.compile(r"^\d+\.\d+\.\d+$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")

REQUIRED_TEMPLATE_MARKERS = (
    "Component Package (Peanuts)",
    "## Interface",
    "## Invariants",
    "## Side Effects",
    "Repository Root (Blueprint / Hay)",
    "## System Overview",
    "## Global Invariants",
    "## Global Side Effects",
    "Intermediate Blueprint",
    "## Subdirectories & Boundaries",
)


def fail(message: str) -> None:
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        fail("missing frontmatter")
    end = text.find("\n---\n", 4)
    if end == -1:
        fail("unterminated frontmatter")
    fields: dict[str, str] = {}
    current: str | None = None
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        if line.startswith(" ") and current:
            fields[current] = fields[current] + " " + line.strip()
            continue
        if ":" not in line:
            fail(f"frontmatter line without a key: {line}")
        key, value = line.split(":", 1)
        current = key.strip()
        fields[current] = value.strip().strip("\"'")
    return fields


def check_manifest() -> None:
    path = ROOT / ".cursor-plugin" / "plugin.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    name = data.get("name", "")
    if not NAME_RE.match(name):
        fail(f"plugin name is not kebab-case: {name}")
    if name != "egm-bootstrap-grok":
        fail(f"unexpected plugin name: {name}")
    if not VERSION_RE.match(str(data.get("version", ""))):
        fail("plugin version is not semantic")
    if not str(data.get("description", "")).strip():
        fail("plugin description is empty")
    if data.get("license") != "Apache-2.0":
        fail("plugin license must be Apache-2.0")
    for key in ("skills", "agents", "rules", "commands", "hooks", "mcpServers"):
        if key in data:
            fail(f"manifest sets {key}; folder discovery should stay implicit")


def check_skill(directory: Path) -> None:
    skill = directory / "SKILL.md"
    text = skill.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) >= MAX_SKILL_LINES:
        fail(f"{skill} has {len(lines)} lines")
    fields = frontmatter(text)
    if fields.get("name") != directory.name:
        fail(f"{skill} name does not match {directory.name}")
    if not fields.get("description"):
        fail(f"{skill} description is empty")
    if fields.get("license") != "Apache-2.0":
        fail(f"{skill} license must be Apache-2.0")
    if fields.get("disable-model-invocation") != "true":
        fail(f"{skill} must set disable-model-invocation: true")
    for match in LINK_RE.findall(text):
        target = match.split("#", 1)[0]
        if not target or "://" in target:
            continue
        if target.startswith("references/"):
            rest = target[len("references/") :]
            if "/" in rest:
                fail(f"{skill} nests a reference: {target}")
        resolved = (skill.parent / target).resolve()
        if not resolved.is_file():
            fail(f"{skill} links to a missing file: {target}")


def check_templates_and_schema() -> None:
    templates = (
        ROOT / "skills" / "egm-bootstrap" / "references" / "templates.md"
    ).read_text(encoding="utf-8")
    for marker in REQUIRED_TEMPLATE_MARKERS:
        if marker not in templates:
            fail(f"templates.md missing {marker}")
    schema_path = (
        ROOT / "skills" / "egm-bootstrap" / "references" / "worker-return.schema.json"
    )
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    if "subtree_index" not in schema.get("properties", {}):
        fail("worker schema has no subtree_index")
    if "subtree_index" not in schema.get("required", []):
        fail("worker schema does not require subtree_index")


def check_agents() -> None:
    agents = ROOT / "agents"
    expected = {
        "egm-bootstrap-worker": False,
        "egm-goldfish-explorer": True,
    }
    found = {path.stem for path in agents.glob("*.md")}
    if found != set(expected):
        fail(f"unexpected agents: {sorted(found)}")
    for path in agents.glob("*.md"):
        fields = frontmatter(path.read_text(encoding="utf-8"))
        if fields.get("name") != path.stem:
            fail(f"{path.name} name does not match the file")
        if not fields.get("description"):
            fail(f"{path.name} description is empty")
        readonly = fields.get("readonly") == "true"
        if readonly != expected[path.stem]:
            fail(f"{path.name} readonly flag is {readonly}")


def check_procedure_text() -> None:
    bootstrap = (ROOT / "skills" / "egm-bootstrap" / "SKILL.md").read_text(
        encoding="utf-8"
    )
    for phrase in (
        "is_worker",
        "egm-drift-report",
        "15",
        "egm-goldfish-explorer",
        "top-level agent",
    ):
        if phrase not in bootstrap:
            fail(f"egm-bootstrap SKILL.md missing {phrase}")
    drift = (ROOT / "skills" / "egm-drift-report" / "SKILL.md").read_text(
        encoding="utf-8"
    )
    for phrase in ("DRIFT_REPORT.md", "Do not spawn subagents", "No drift detected."):
        if phrase not in drift:
            fail(f"egm-drift-report SKILL.md missing {phrase}")
    worker = (
        ROOT / "skills" / "egm-bootstrap" / "references" / "worker-prompt.md"
    ).read_text(encoding="utf-8")
    if "nesting limit: worker cannot spawn a scout" not in worker:
        fail("worker prompt missing the nesting stop")


def check_example() -> None:
    root = ROOT / "examples" / "tiny-tree"
    greet = (root / "app" / "greet.py").read_text(encoding="utf-8")
    format_py = (root / "lib" / "format.py").read_text(encoding="utf-8")
    if "def greet" not in greet or "def normalize" not in format_py:
        fail("tiny-tree is missing greet or normalize")


def main() -> None:
    check_manifest()
    skill_root = ROOT / "skills"
    skills = [path for path in skill_root.iterdir() if (path / "SKILL.md").is_file()]
    names = sorted(path.name for path in skills)
    if names != ["egm-bootstrap", "egm-drift-report"]:
        fail(f"unexpected skills: {names}")
    for directory in skills:
        check_skill(directory)
    check_templates_and_schema()
    check_agents()
    check_procedure_text()
    check_example()
    print("ok")


if __name__ == "__main__":
    main()
