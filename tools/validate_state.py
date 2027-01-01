#!/usr/bin/env python3
"""Validate STUDIO_STATE.md with status-aware evidence rules (stdlib only)."""
from __future__ import annotations
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / "STUDIO_STATE.md"
ORDER = ["planned", "specified", "implemented", "built", "tested", "validated", "released"]
NEEDS_EVIDENCE = set(ORDER[1:])
PHASES = set("ABCDEFGHIJKLMNOZ")
BUILD_STATUS = {"not_started", "failing", "passing"}
REPORT_SUFFIXES = {".md", ".json", ".txt", ".log"}


def load_block(text: str) -> str:
    match = re.search(r"```yaml state\n(.*?)```", text, re.S)
    if not match:
        raise ValueError("STUDIO_STATE.md: missing the ```yaml state block")
    return match.group(1)


def parse(block: str):
    project, systems, section = {}, {}, None
    for raw in block.splitlines():
        line = raw.split("#", 1)[0].rstrip()
        if not line.strip():
            continue
        if not line.startswith(" "):
            section = line.strip().rstrip(":")
        elif section == "project":
            key, _, value = line.strip().partition(":")
            project[key.strip()] = value.strip()
        elif section == "systems":
            match = re.match(r"\s*([\w_]+)\s*:\s*\{(.*)\}\s*$", line)
            if not match:
                raise ValueError(f"cannot read system line: {line.strip()}")
            name, body = match.groups()
            fields = {p.split(":", 1)[0].strip(): p.split(":", 1)[1].strip()
                      for p in body.split(",") if ":" in p}
            evidence = fields.get("evidence", "").strip().strip('"')
            systems[name] = (fields.get("status", "").strip(),
                             None if evidence in {"", "null", "~"} else evidence)
    return project, systems


def evidence_error(status: str, evidence: str | None, root: Path) -> str | None:
    if status not in NEEDS_EVIDENCE:
        return None
    if not evidence:
        return f"status '{status}' requires an evidence path"
    relative = Path(evidence)
    if relative.is_absolute() or ".." in relative.parts or "\\" in evidence:
        return "evidence must be a relative repository path without traversal"
    path = root / relative
    if any(item.is_symlink() for item in [path, *path.parents] if item != root and root in item.parents):
        return "evidence must not use symbolic links"
    if not path.exists():
        return f"evidence '{evidence}' does not exist in the repository"
    if status in {"specified", "implemented"}:
        return None
    if path.stem.lower() == "readme" or (path.is_file() and not path.stat().st_size):
        return "evidence requires a non-empty report, not a README"
    if status == "built":
        if not path.is_file() or not evidence.startswith(("docs/runs/", "docs/qa/")):
            return "status 'built' requires a build report under docs/runs/ or docs/qa/"
        if path.suffix.lower() not in REPORT_SUFFIXES:
            return f"build evidence must be a report ({sorted(REPORT_SUFFIXES)})"
    elif status == "tested":
        if not path.is_file() or not evidence.startswith(("docs/runs/", "docs/qa/")):
            return "status 'tested' requires an execution report under docs/runs/ or docs/qa/, not test source or workflow configuration"
        if path.suffix.lower() not in REPORT_SUFFIXES:
            return f"test evidence must be a report ({sorted(REPORT_SUFFIXES)})"
    elif status == "validated":
        if not path.is_file() or not evidence.startswith("docs/qa/") or path.suffix.lower() != ".md":
            return "status 'validated' requires a Markdown validation report under docs/qa/"
    elif status == "released":
        if not path.is_file() or not evidence.startswith("docs/releases/") or path.suffix.lower() != ".md":
            return "status 'released' requires release notes under docs/releases/"
    return None


def validate(text: str, root: Path = ROOT):
    try:
        project, systems = parse(load_block(text))
    except ValueError as exc:
        return [str(exc)], "", 0, 0
    errors = []
    phase = project.get("phase", "")
    if phase not in PHASES:
        errors.append(f"project.phase '{phase}' is not one of {sorted(PHASES)}")
    if project.get("build_status") not in BUILD_STATUS:
        errors.append(f"project.build_status must be one of {sorted(BUILD_STATUS)}")
    if project.get("playable") not in {"true", "false"}:
        errors.append("project.playable must be true or false")
    if project.get("playable") == "true" and project.get("build_status") != "passing":
        errors.append("project.playable is true while build_status is not 'passing'")
    if not systems:
        errors.append("no system listed")
    for name, (status, evidence) in systems.items():
        if status not in ORDER:
            errors.append(f"{name}: unknown status '{status}' (expected one of {ORDER})")
            continue
        issue = evidence_error(status, evidence, root)
        if issue:
            errors.append(f"{name}: {issue}")
    proven = sum(1 for status, _ in systems.values() if status in NEEDS_EVIDENCE)
    return errors, phase, len(systems), proven


def main() -> int:
    if not STATE.is_file():
        print("✗ STUDIO_STATE.md is missing")
        return 1
    errors, phase, count, proven = validate(STATE.read_text(encoding="utf-8"))
    if errors:
        print("✗ STUDIO_STATE.md is not backed by status-appropriate evidence:")
        for error in errors:
            print("   -", error)
        print("\n   A source file does not prove a build, test, validation or release.")
        return 1
    print(f"✓ studio state: phase {phase}, {count} system(s), {proven} backed by status-appropriate evidence")
    return 0


if __name__ == "__main__":
    sys.exit(main())
