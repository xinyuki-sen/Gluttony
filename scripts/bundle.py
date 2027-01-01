#!/usr/bin/env python3
"""Bundle Gluttony SKILL.md files into web-chatbot-ready Markdown packs.

Outputs:
  - dist/INDEX.md: Compact table of contents (name + trigger description).
  - dist/gluttony-pack.md: Combined skill pack with a router mandate header.

Usage:
  python scripts/bundle.py
  python scripts/bundle.py --skills uxpeak-frontend-design,appsec-threat-audit --out dist/build-pack.md
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
DIST_DIR = ROOT / "dist"


def parse_frontmatter(raw: str) -> tuple[dict[str, str], str]:
    """Extract simple YAML frontmatter key/values and return (meta, body)."""
    match = re.match(r"^---\r?\n([\s\S]*?)\r?\n---\r?\n?", raw)
    if not match:
        return {}, raw.strip()

    block = match.group(1)
    body = raw[match.end():].strip()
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
    return meta, body


def load_skills(
    only_skills: set[str] | None = None,
    include_deprecated: bool = False,
) -> list[dict]:
    """Discover and parse all matching SKILL.md files under skills/."""
    if not SKILLS_DIR.is_dir():
        raise FileNotFoundError(f"Skills directory not found: {SKILLS_DIR}")

    items: list[dict] = []
    for skill_dir in sorted(SKILLS_DIR.iterdir(), key=lambda p: p.name.lower()):
        if not skill_dir.is_dir():
            continue
        if only_skills and skill_dir.name not in only_skills:
            continue

        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            continue

        raw = skill_md.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(raw)
        status = meta.get("status", "active").lower()
        if status == "deprecated" and not include_deprecated:
            continue

        items.append({
            "id": skill_dir.name,
            "name": meta.get("name", skill_dir.name),
            "description": meta.get("description", "No description provided."),
            "status": status,
            "lines": len(raw.splitlines()),
            "has_refs": (skill_dir / "references").is_dir(),
            "has_scripts": (skill_dir / "scripts").is_dir(),
            "body": body,
        })

    return items


def build_index(skills: list[dict]) -> str:
    """Render compact INDEX.md content."""
    lines = [
        "# Gluttony Skill Index",
        "",
        f"Total active skills: **{len(skills)}**",
        "",
        "| Skill | Lines | Extras | Trigger Description |",
        "| :--- | ---: | :--- | :--- |",
    ]
    for s in skills:
        extras = []
        if s["has_refs"]:
            extras.append("references/")
        if s["has_scripts"]:
            extras.append("scripts/")
        extra_str = ", ".join(extras) if extras else "—"
        desc = s["description"].replace("|", "\\|")
        lines.append(f"| `{s['name']}` | {s['lines']} | {extra_str} | {desc} |")

    lines.append("")
    return "\n".join(lines)


def build_pack(skills: list[dict]) -> str:
    """Render combined chatbot knowledge pack."""
    parts = [
        "# Gluttony — Personal Agent Skills Pack",
        "",
        "## Mandate for AI Assistant",
        "Before starting any task, scan the Skill Index below. If one or more skills match the user's request, load their section in this document and follow their rules strictly.",
        "",
        "## Skill Index",
        "",
    ]

    for s in skills:
        parts.append(f"- **`{s['name']}`**: {s['description']}")

    parts.extend(["", "---", ""])

    for s in skills:
        parts.extend([
            f"<!-- SKILL: {s['name']} -->",
            f"# Skill: {s['name']}",
            f"> **Trigger:** {s['description']}",
            "",
            s["body"],
            "",
            "---",
            "",
        ])

    return "\n".join(parts)


def main() -> None:
    parser = argparse.ArgumentParser(description="Bundle Gluttony skills for web chatbots.")
    parser.add_argument(
        "--skills",
        help="Comma-separated list of skill folder names to include (default: all).",
        default="",
    )
    parser.add_argument(
        "--out",
        help="Output path for the combined pack (default: dist/gluttony-pack.md).",
        default=str(DIST_DIR / "gluttony-pack.md"),
    )
    parser.add_argument(
        "--include-deprecated",
        action="store_true",
        help="Include skills marked status: deprecated.",
    )
    args = parser.parse_args()

    only = {s.strip() for s in args.skills.split(",") if s.strip()} or None
    skills = load_skills(only_skills=only, include_deprecated=args.include_deprecated)

    if not skills:
        raise SystemExit("No matching skills found to bundle.")

    DIST_DIR.mkdir(parents=True, exist_ok=True)

    index_path = DIST_DIR / "INDEX.md"
    index_content = build_index(skills)
    index_path.write_text(index_content, encoding="utf-8")

    pack_path = Path(args.out)
    if not pack_path.is_absolute():
        pack_path = ROOT / pack_path
    pack_path.parent.mkdir(parents=True, exist_ok=True)
    pack_content = build_pack(skills)
    pack_path.write_text(pack_content, encoding="utf-8")

    approx_tokens = len(pack_content) // 4
    print(f"Bundled {len(skills)} skills:")
    for s in skills:
        print(f"  - {s['name']} ({s['lines']} lines)")
    print(f"\nOutputs:")
    print(f"  - {index_path.relative_to(ROOT)} ({len(index_content.splitlines())} lines)")
    print(f"  - {pack_path.relative_to(ROOT)} ({len(pack_content.splitlines())} lines, ~{approx_tokens:,} tokens)")


if __name__ == "__main__":
    main()
