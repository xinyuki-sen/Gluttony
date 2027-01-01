# Agent Skills Ecosystem Repositories

This reference catalogs the primary specification and community repositories
that shaped the `SKILL.md` standard and `skill-creator` conventions.

## 1. Official Standard & Reference Implementations
- **`anthropics/skills`** — https://github.com/anthropics/skills
  - Origin of the `SKILL.md` format, `skills/skill-creator/SKILL.md`, production document skills (`docx`, `pdf`, `pptx`, `xlsx`), and the `/spec` folder.
- **`agentskills/agentskills`** — https://github.com/agentskills/agentskills
  - Formal open specification and guidelines for the universal Agent Skills ecosystem (hosted at https://agentskills.io).
- **`openai/skills`** — https://github.com/openai/skills
  - OpenAI's official Skills Catalog for Codex and ChatGPT agent environments, standardizing workflow packaging and tool integration.
- **`github/awesome-copilot`** — https://github.com/github/awesome-copilot
  - Official GitHub Copilot collection featuring custom instructions and built-in agent skills under `.github/skills/` conventions.

## 2. Frameworks, Tooling & Curated Collections
- **`vercel-labs/agent-skills`** — https://github.com/vercel-labs/agent-skills
  - Official Vercel agent skills (`deploy-to-vercel`, `react-best-practices`, `web-design-guidelines`) paired with the `npx skills` CLI (`find` / `add`).
- **`remotion-dev/skills`** — https://github.com/remotion-dev/skills (docs: https://www.remotion.dev/docs/agents/skills)
  - Official Remotion agent skills (`remotion-render`, `remotion-best-practices`, `remotion-markup`) under the Remotion License.
- **`trailofbits/skills`** — https://github.com/trailofbits/skills
  - Official Trail of Bits security auditing skills (`supply-chain-risk-auditor`, `insecure-defaults`, `audit-context-building`) under CC BY-SA 4.0.
- **`obra/superpowers`** — https://github.com/obra/superpowers
  - Process-focused agentic skills framework enforcing disciplined engineering loops (`brainstorming`, `systematic-debugging`, `test-driven-development`).
- **`ComposioHQ/awesome-claude-skills`** — https://github.com/ComposioHQ/awesome-claude-skills
  - Large community-maintained collection of Claude-compatible skills and workflow automations.
- **`kodustech/awesome-agent-skills`** — https://github.com/kodustech/awesome-agent-skills
  - Curated cross-agent directory of `SKILL.md` workflows for coding agents.

## Local Platform Reference
- **Antigravity Customizations Guide:** `~/.gemini/antigravity/builtin/skills/agy-customizations/SKILL.md` (documents workspace `.agents/skills/` and global `~/.gemini/config/skills/` discovery and priority).
