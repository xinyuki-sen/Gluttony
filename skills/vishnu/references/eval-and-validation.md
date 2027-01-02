# Trigger Evaluations & Cross-Platform Discovery

## 1. Trigger Evaluation (`eval_set.json`)

To prevent **under-triggering** (agent misses the skill) and **over-triggering**
(agent activates the skill on unrelated tasks), every non-vendored skill
maintains a lightweight `eval_set.json` inside `references/`:

```json
{
  "skill": "your-skill-name",
  "cases": [
    {
      "prompt": "Realistic user request that SHOULD activate this skill",
      "should_trigger": true
    },
    {
      "prompt": "Adjacent request that should NOT activate this skill",
      "should_trigger": false
    }
  ]
}
```

### Tuning Rules
- If a `should_trigger: true` prompt fails, add the missing domain verb/noun to `description`.
- If a `should_trigger: false` prompt triggers, narrow `description` with explicit boundaries (e.g., *"Use only for X; do not use for Y"*).

---

## 2. Cross-Platform Discovery Paths

| Platform / Tool | Workspace Path | Global Path |
| :--- | :--- | :--- |
| **Antigravity** | `.agents/skills/<name>/SKILL.md` | `~/.gemini/config/skills/<name>/SKILL.md` |
| **Claude Code** | `.claude/skills/<name>/SKILL.md` | `~/.claude/skills/<name>/SKILL.md` |
| **GitHub Copilot** | `.github/skills/<name>/SKILL.md` | `~/.copilot/skills/<name>/SKILL.md` |
| **OpenAI Codex / `npx skills`** | `skills/<name>/SKILL.md` | `~/.codex/skills/<name>/SKILL.md` |
| **Universal (MCP)** | Any repo path exposed via `search_skills` / `get_skill` | Same |

---

## 3. Automated Validator Checks (`validate_skill.py`)

Run `python skills/vishnu/scripts/validate_skill.py skills/<skill-name>` before
committing any skill change. Warnings never fail the exit code (exit `0`);
errors fail with exit `1`.

- **Structural checks (all skills):**
  - Valid YAML frontmatter (`name` 1–64 chars matching folder, `description` 10–1,024 chars, optional `compatibility` ≤ 500 chars) and nested `metadata:` scalars (`status`, `vendored`).
  - Line budget: `< 500` lines max (`ERROR`), `< 200` lines recommended (`WARN`).
  - Relative links (`./references/...`, `./scripts/...`) must resolve to real files.
- **Content checks (non-vendored skills only):**
  - **Generic-phrase lint (`WARN`):** Flags filler phrases in the `SKILL.md` body (e.g., *"write clean code"*, *"follow best practices"*). Frontmatter `description` is excluded.
  - **Required sections (`ERROR`):** Body must include a non-trigger boundary section (`## When Not to Trigger` / `Should-Not-Trigger`) and a verification section (`Verification` / `Validate` / `Checklist`).
  - **Trigger eval set (`ERROR`):** Checks for `references/eval_set.json` with ≥ 3 positive and ≥ 3 negative cases. Missing or malformed `eval_set.json` is an error in both `validate_skill.py` and `scripts/repo-checks.py` (uniform policy — the grandfathered exemption list is empty; see `docs/skill-gate.md`).
- **Vendored exemption:** Skills with a `CREDITS.md` file in their folder or `metadata.vendored: true` in frontmatter are automatically exempt from content checks so upstream files never need to diverge.
