#!/usr/bin/env python3
"""Validate an Agent Skill folder against the agentskills.io specification."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]+\]\((\./[^)#]+)\)")
NON_TRIGGER_RE = re.compile(
    r"(?im)^(?:#{1,6}\s+.*(?:when not to (?:trigger|use)|should[- ]not[- ]trigger|non[- ]triggers?)|(?:-\s*)?\*\*should[- ]not[- ]trigger)"
)
VERIFICATION_RE = re.compile(
    r"(?im)^#{1,6}\s+.*(?:verif(?:y|ication)|validat(?:e|ion)|checklist)"
)
GENERIC_PHRASES = (
    "write clean code",
    "follow best practices",
    "handle errors appropriately",
    "use appropriate naming",
    "ensure high quality",
    "follow industry standards",
    "write maintainable code",
    "keep code modular",
)


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    """Extract top-level YAML frontmatter scalars and nested metadata: keys."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("SKILL.md must start with '---' YAML frontmatter.")

    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        raise ValueError("Closing '---' for YAML frontmatter not found.")

    fm_lines = lines[1:end_idx]
    body = "\n".join(lines[end_idx + 1 :])

    fields: dict[str, str] = {}
    current_key: str | None = None
    block_lines: list[str] = []

    def flush() -> None:
        if current_key is not None:
            fields[current_key] = " ".join(
                part.strip() for part in block_lines if part.strip()
            ).strip().strip("\"'")

    for raw in fm_lines:
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        nested_match = re.match(r"^[ \t]+([a-zA-Z0-9_-]+):\s*(.*)$", raw)
        if not raw.startswith((" ", "\t")) and ":" in raw:
            flush()
            key, val = raw.split(":", 1)
            current_key = key.strip()
            val = val.strip()
            block_lines = [] if val in (">-", ">", "|-", "|", "") else [val]
        elif current_key == "metadata" and nested_match:
            n_key = nested_match.group(1).strip()
            n_val = nested_match.group(2).strip().strip("\"'")
            if n_key not in fields:
                fields[n_key] = n_val
        elif current_key is not None and raw.startswith((" ", "\t")):
            if block_lines or raw.strip():
                block_lines.append(raw)
    flush()
    return fields, body


def validate_skill(skill_dir: Path) -> tuple[list[str], list[str]]:
    """Return (errors, warnings) for the given skill directory."""
    errors: list[str] = []
    warnings: list[str] = []

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"Missing required file: {skill_md}"], warnings

    content = skill_md.read_text(encoding="utf-8")
    total_lines = len(content.splitlines())

    try:
        fields, body = parse_frontmatter(content)
    except ValueError as exc:
        return [str(exc)], warnings

    name = fields.get("name", "")
    if not name:
        errors.append("Missing required frontmatter field: 'name'.")
    else:
        if not (1 <= len(name) <= 64):
            errors.append(f"'name' length is {len(name)} (must be 1-64 chars).")
        if not NAME_RE.match(name):
            errors.append(
                f"'name' ({name!r}) must use lowercase letters, digits, and single hyphens."
            )
        if name != skill_dir.name:
            errors.append(
                f"'name' ({name!r}) must match directory name ({skill_dir.name!r})."
            )

    desc = fields.get("description", "")
    if not desc:
        errors.append("Missing required frontmatter field: 'description'.")
    elif not (10 <= len(desc) <= 1024):
        errors.append(
            f"'description' length is {len(desc)} (must be 10-1024 chars)."
        )

    compat = fields.get("compatibility", "")
    if compat and len(compat) > 500:
        errors.append(
            f"'compatibility' length is {len(compat)} (max 500 chars)."
        )

    if total_lines > 500:
        errors.append(
            f"SKILL.md has {total_lines} lines (exceeds 500-line spec recommendation)."
        )
    elif total_lines > 200:
        warnings.append(
            f"SKILL.md has {total_lines} lines (recommended < 200 lines for lean context)."
        )

    for match in LINK_RE.finditer(content):
        rel_path = match.group(1)
        target = (skill_dir / rel_path).resolve()
        if not target.exists():
            errors.append(f"Broken relative link in SKILL.md: {rel_path}")

    is_vendored = (
        (skill_dir / "CREDITS.md").is_file()
        or fields.get("vendored", "").lower() == "true"
    )
    if not is_vendored:
        body_lower = body.lower()
        for phrase in GENERIC_PHRASES:
            if phrase in body_lower:
                warnings.append(
                    f"Generic filler phrase in body: {phrase!r} (replace with concrete rules)."
                )

        if not NON_TRIGGER_RE.search(body):
            errors.append(
                "Missing non-trigger boundary section (e.g., '## When Not to Trigger' or 'Should-Not-Trigger')."
            )

        if not VERIFICATION_RE.search(body):
            errors.append(
                "Missing verification section (e.g., '## Verification', 'Validate', or 'Checklist')."
            )

        eval_path = skill_dir / "references" / "eval_set.json"
        if not eval_path.is_file():
            errors.append(
                "Missing required references/eval_set.json (>= 3 positive and >= 3 negative trigger cases; see docs/skill-gate.md)."
            )
        else:
            try:
                eval_data = json.loads(eval_path.read_text(encoding="utf-8"))
                cases = eval_data.get("cases", []) if isinstance(eval_data, dict) else []
                pos = sum(1 for c in cases if isinstance(c, dict) and c.get("should_trigger") is True)
                neg = sum(1 for c in cases if isinstance(c, dict) and c.get("should_trigger") is False)
                if pos < 3 or neg < 3:
                    errors.append(
                        f"references/eval_set.json needs >= 3 positive and >= 3 negative cases (found {pos}+/{neg}-)."
                    )
            except (OSError, json.JSONDecodeError) as exc:
                errors.append(f"Invalid JSON in references/eval_set.json: {exc}")

    return errors, warnings


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python validate_skill.py <path-to-skill-dir>")
        return 2

    skill_dir = Path(sys.argv[1]).resolve()
    if not skill_dir.is_dir():
        print(f"ERROR: Not a directory: {skill_dir}")
        return 2

    errors, warnings = validate_skill(skill_dir)
    for warn in warnings:
        print(f"WARN: {warn}")
    for err in errors:
        print(f"ERROR: {err}")

    if errors:
        print(f"FAILED: {len(errors)} error(s), {len(warnings)} warning(s).")
        return 1

    print(f"PASS: {skill_dir.name} is valid ({len(warnings)} warning(s)).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
