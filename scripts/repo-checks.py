#!/usr/bin/env python3
"""Repository-level governance checks for Gluttony.

Enforces:
  1. Hard cap of 15 active (non-deprecated) skills.
  2. Cluster coverage for every active skill via CLUSTER_MAP.
  3. Graduated references/eval_set.json requirement (ERROR for new non-vendored skills;
     existing 4 skills are grandfathered until their eval sets are authored).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

ACTIVE_SKILL_CAP = 15

# Single machine-readable source of truth for skill cluster assignments
# (shared with scripts/audit-report.py; docs/cluster-map.md mirrors this for humans).
CLUSTER_MAP: dict[str, str] = {
    "vishnu": "meta-authoring",
    "appsec-threat-audit": "ship-quality-software",
    "code-craft": "ship-quality-software",
    "uxpeak-frontend-design": "ship-good-ui",
    "web-design-guidelines": "ship-good-ui",
    "app-demo-video": "communicate",
    "remotion-render": "communicate",
    "blender-ai-video": "communicate",
}

# Existing non-vendored skills grandfathered for missing references/eval_set.json
# (warning-only in validate_skill.py). Shrink this set as eval_set.json files are added.
GRANDFATHERED_NO_EVAL: set[str] = {
    "vishnu",
    "appsec-threat-audit",
    "uxpeak-frontend-design",
    "app-demo-video",
}


def parse_frontmatter(raw: str) -> dict[str, str]:
    """Extract top-level YAML frontmatter scalars and nested metadata: keys."""
    match = re.match(r"^---\r?\n([\s\S]*?)\r?\n---\r?\n?", raw)
    if not match:
        return {}

    block = match.group(1)
    meta: dict[str, str] = {}
    current_key: str | None = None
    buffer: list[str] = []

    def flush() -> None:
        if current_key is not None:
            meta[current_key] = " ".join(buffer).strip().strip('"').strip("'")

    for line in block.splitlines():
        nested_match = re.match(r"^[ \t]+([a-zA-Z0-9_-]+):\s*(.*)$", line)
        key_match = re.match(r"^([a-zA-Z0-9_-]+):\s*(.*)$", line)
        if key_match and not line.startswith((" ", "\t")):
            flush()
            current_key = key_match.group(1).strip()
            val = key_match.group(2).strip()
            buffer = [] if val in (">", ">-", "|", "|-", "") else [val]
        elif current_key == "metadata" and nested_match:
            n_key = nested_match.group(1).strip()
            n_val = nested_match.group(2).strip().strip('"').strip("'")
            if n_key not in meta:
                meta[n_key] = n_val
        elif current_key is not None and (line.startswith((" ", "\t")) or line.strip() == ""):
            if line.strip():
                buffer.append(line.strip())

    flush()
    return meta


def load_skill_records() -> list[dict]:
    """Discover all skills under skills/ and return parsed metadata records."""
    if not SKILLS_DIR.is_dir():
        raise FileNotFoundError(f"Skills directory not found: {SKILLS_DIR}")

    records: list[dict] = []
    for skill_dir in sorted(SKILLS_DIR.iterdir(), key=lambda p: p.name.lower()):
        if not skill_dir.is_dir():
            continue
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            continue

        raw = skill_md.read_text(encoding="utf-8")
        meta = parse_frontmatter(raw)
        status = meta.get("status", "active").lower()
        is_vendored = (
            (skill_dir / "CREDITS.md").is_file()
            or meta.get("vendored", "").lower() == "true"
        )
        has_eval = (skill_dir / "references" / "eval_set.json").is_file()

        records.append({
            "id": skill_dir.name,
            "status": status,
            "lines": len(raw.splitlines()),
            "is_vendored": is_vendored,
            "has_eval": has_eval,
            "cluster": CLUSTER_MAP.get(skill_dir.name),
        })
    return records


def run_checks() -> int:
    """Run repository governance checks and return exit code (0=pass, 1=fail)."""
    records = load_skill_records()
    active = [r for r in records if r["status"] != "deprecated"]
    errors: list[str] = []
    warnings: list[str] = []

    if len(active) > ACTIVE_SKILL_CAP:
        errors.append(
            f"Active skill count ({len(active)}) exceeds hard cap of {ACTIVE_SKILL_CAP}. "
            "Deprecate or merge an existing skill first (see docs/cluster-map.md)."
        )

    for r in active:
        sid = r["id"]
        if not r["cluster"]:
            errors.append(
                f"Active skill '{sid}' has no cluster entry in CLUSTER_MAP (scripts/repo-checks.py)."
            )
        if not r["is_vendored"] and not r["has_eval"]:
            if sid in GRANDFATHERED_NO_EVAL:
                warnings.append(
                    f"Grandfathered skill '{sid}' is missing references/eval_set.json."
                )
            else:
                errors.append(
                    f"New skill '{sid}' is missing required references/eval_set.json (see docs/skill-gate.md)."
                )

    for warn in warnings:
        print(f"WARN: {warn}")
    for err in errors:
        print(f"ERROR: {err}")

    if errors:
        print(
            f"FAILED: {len(errors)} repo check error(s) "
            f"(active={len(active)}/{ACTIVE_SKILL_CAP})."
        )
        return 1

    print(
        f"PASS: Repo checks passed (active={len(active)}/{ACTIVE_SKILL_CAP}, "
        f"{len(warnings)} warning(s))."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
