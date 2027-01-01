---
name: vishnu
description: >-
  Use this skill whenever the user wants to create, refactor, audit, or
  benchmark an AI agent skill (SKILL.md). Enforces the agentskills.io v1
  specification, progressive disclosure budgets, trigger evaluation sets, and
  automated validation across Antigravity, Claude Code, Codex, Copilot, and
  Cursor.
license: MIT
compatibility: Universal Markdown (SKILL.md); optional Python 3.9+ for validate_skill.py
metadata:
  version: "1.1.0"
  status: active
  last_reviewed: "2026-12"
  spec: "agentskills.io"
---

# Skill Creator

Create modular, portable, and infinitely scalable `SKILL.md` packages aligned
with the open **Agent Skills specification** (`agentskills.io`) and modern
multi-agent ecosystems.

---

## Spec & Budget Metrics (2026 Standard)

| Component | Hard Limit / Target | Why It Matters |
| :--- | :--- | :--- |
| **`name`** | **1–64 chars**, `^[a-z0-9]+(-[a-z0-9]+)*$`, matches folder | Prevents cross-platform path & registry collisions |
| **`description`** | **10–1,024 chars** (target **~50–100 words**) | Loaded at startup; drives trigger accuracy |
| **`compatibility`** | **0–500 chars** (optional) | Declares runtime, packages, or network needs |
| **Tier 1 (Discovery)** | ~75–100 tokens per skill | Keeps 100+ skills lightweight in startup index |
| **Tier 2 (`SKILL.md`)** | **< 500 lines** max (**< 200 lines** ideal) | Prevents mid-context instruction dilution |
| **Tier 3 (`references/`, `scripts/`)** | Loaded on demand (0 startup tokens) | Holds templates, schemas, and deterministic scripts |

---

## Directory Layout

```text
skills/<skill-name>/
├── SKILL.md                  # Required: frontmatter + core workflow (< 200 lines ideal)
├── references/               # Optional: templates, checklists, eval schemas
├── scripts/                  # Optional: deterministic validators & helpers
└── assets/                   # Optional: boilerplate files or static assets
```

- Ecosystem patterns from 8 reference repos: [ecosystem-repos.md](./references/ecosystem-repos.md)
- Trigger evals & cross-platform paths: [eval-and-validation.md](./references/eval-and-validation.md)
- Multi-skill composition & conflict resolution: [fusion-spec.md](./references/fusion-spec.md)

---

## Creation & Enhancement Workflow

### Step 1: Define Scope, Triggers & Non-Triggers
- **Intake Gate (Gluttony):** Before scaffolding a new skill, pass the Novelty Test and 6-item checklist in [skill-gate.md](../../docs/skill-gate.md).
- **Problem:** What recurring mistake or multi-step workflow does this solve?
- **Should-Trigger:** 3–5 concrete user intents that must activate this skill.
- **Should-Not-Trigger:** Adjacent tasks that belong to other skills (prevents over-triggering).

### Step 2: Scaffold from the Spec Template
1. Create `skills/<skill-name>/` matching `name` exactly.
2. Copy [skill-template.md](./references/skill-template.md) into `SKILL.md`.
3. Write `description` in **third person**, stating both **what** it does and **when** to trigger it.
4. Use `metadata` as a flat string-to-string map (`version`, `status`, `last_reviewed`).

### Step 3: Author Lean Instructions
- Keep `SKILL.md` focused on **your** unique procedures, hard constraints, and verification steps.
- Omit generic advice the model already knows.
- Move bulky examples, tables, or schemas into `references/` and link them with relative paths (`./references/...`).
- Move repeatable checks or formatting into `scripts/` rather than prose.

### Step 4: Build Trigger Evals (Recommended for Core Skills)
- Add `references/eval_set.json` with balanced **positive** (should trigger) and **negative** (should not trigger) prompts per [eval-and-validation.md](./references/eval-and-validation.md).

### Step 5: Validate Automatically
Run the bundled validator before finishing any new or modified skill:

```bash
python skills/vishnu/scripts/validate_skill.py skills/<skill-name>
```

Confirm all checks pass:
- `name` format, length (1–64), and folder-name match
- `description` length (10–1,024) and `compatibility` length (≤ 500)
- `SKILL.md` line budget (< 500 max, < 200 recommended)
- All relative `./references/`, `./scripts/`, and `./assets/` links resolve to real files
- Non-vendored content checks: `## When Not to Trigger` + verification section present, generic-phrase lint (`WARN`), and `references/eval_set.json` (`WARN` in `validate_skill.py`, `ERROR` for new skills in `scripts/repo-checks.py`)
