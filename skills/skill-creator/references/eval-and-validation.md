# Trigger Evaluations & Cross-Platform Discovery

## 1. Trigger Evaluation (`eval_set.json`)

To prevent **under-triggering** (agent misses the skill) and **over-triggering**
(agent activates the skill on unrelated tasks), maintain a lightweight
`eval_set.json` inside `references/` for high-frequency skills:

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
