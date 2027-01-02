# Gluttony

![Validate Skills](https://github.com/xinyuki-sen/Gluttony/actions/workflows/validate.yml/badge.svg)

A curated collection of reusable AI agent skills (`SKILL.md`), organized by category, with validation, bundling, local multi-agent syncing, and an interactive registry + Skill Forge ([`index.html`](./index.html)).

## Skills

### Meta / Authoring
| Skill | Source | Purpose |
| :--- | :--- | :--- |
| [`vishnu`](./skills/vishnu/SKILL.md) | Original | Create, refactor, audit, and benchmark AI agent skills (`SKILL.md`) following the `agentskills.io` v1 spec. |

### Code Quality & Security
| Skill | Source | Purpose |
| :--- | :--- | :--- |
| [`code-craft`](./skills/code-craft/SKILL.md) | Original | Review, restructure, and rewrite code into clean, optimized, non-AI-slop form across Python, JavaScript, TypeScript, HTML, CSS, and Rust. |
| [`appsec-threat-audit`](./skills/appsec-threat-audit/SKILL.md) | Original | Evidence-grounded application security, threat modeling, and adversarial verification across frontend, backend/database, SSRF, dependencies, and auth/RLS/Firebase rules. |

### Design & UI
| Skill | Source | Purpose |
| :--- | :--- | :--- |
| [`uxpeak-frontend-design`](./skills/uxpeak-frontend-design/SKILL.md) | Original | Engineering-ready frontend UI/UX design and review principles for flows, forms, cards, filters, onboarding, empty/error states, and recovery-first journeys. |
| [`web-design-guidelines`](./skills/web-design-guidelines/SKILL.md) | Vendored ([`vercel-labs/agent-skills`](https://github.com/vercel-labs/agent-skills)) | Line-by-line UI compliance audit for accessibility, focus states, performance, and web interface best practices. |

### Media & Demos
| Skill | Source | Purpose |
| :--- | :--- | :--- |
| [`app-demo-video`](./skills/app-demo-video/SKILL.md) | Original | End-to-end product demo video pipeline pairing real UI capture (Playwright or manual, test data only) with AI scripting, voiceover, and Remotion + FFmpeg assembly. |
| [`blender-ai-video`](./skills/blender-ai-video/SKILL.md) | Original | Blender-assisted AI video workflows: low-poly 3D blocking as camera/motion references, smooth camera keyframing, FBX asset recovery, image-sequence rendering, and VSE assembly. |
| [`remotion-render`](./skills/remotion-render/SKILL.md) | Vendored ([`remotion-dev/skills`](https://github.com/remotion-dev/skills)) | Remotion CLI rendering guide for exporting compositions as video, audio, still frames, or OpenTimelineIO timelines. |

## Tooling

- **Validate all skills & repo checks:** `powershell -ExecutionPolicy Bypass -File scripts/validate-all.ps1` (runs `skills/vishnu/scripts/validate_skill.py` on every folder in `skills/` and `scripts/repo-checks.py`).
- **Repo governance checks (cap, clusters, eval gate):** `python scripts/repo-checks.py`.
- **Quarterly audit report:** `python scripts/audit-report.py` (prints status, line count, git age, cluster, and cap usage).
- **Bundle for web chatbots:** `python scripts/bundle.py` (generates [`dist/INDEX.md`](./dist/INDEX.md) and [`dist/gluttony-pack.md`](./dist/gluttony-pack.md)).
- **Sync to local agents:** `powershell -ExecutionPolicy Bypass -File scripts/sync-local.ps1` (links `skills/*` via directory junctions into Antigravity, Claude Code, Codex/OpenCode, and Cursor).
- **Install Git hooks:** `powershell -ExecutionPolicy Bypass -File scripts/install-hooks.ps1` (runs validation on `pre-commit` and local sync on `post-commit` / `post-merge`).

## Curation & Governance

- **Intake Gate & Novelty Test:** [`docs/skill-gate.md`](./docs/skill-gate.md) — 6-test checklist, candidate template, and graduated `eval_set.json` policy.
- **Cluster Map & 15-Skill Cap:** [`docs/cluster-map.md`](./docs/cluster-map.md) — cluster assignments, `>30%` merge-over-add rule, and 90-day deprecation policy.
- **Quarterly Audit Ritual:** [`docs/quarterly-audit.md`](./docs/quarterly-audit.md) — periodic review checklist and keep/tighten/merge/deprecate/kill rules.

## Structure

Each skill lives under `skills/<skill-name>/SKILL.md` for direct discovery by agent runtimes. Vendored skills are kept in their own folders alongside `CREDITS.md` (and upstream `LICENSE.md` where applicable) so they can be updated cleanly.

## Licensing

- **Original skills** (`vishnu`, `code-craft`, `appsec-threat-audit`, `uxpeak-frontend-design`, `app-demo-video`, `blender-ai-video`) and repo tooling: **MIT** (see [`LICENSE`](./LICENSE)).
- **Vendored skills** (`web-design-guidelines`, `remotion-render`): retain their respective upstream licenses and attribution — see each skill folder's `LICENSE.md` and `CREDITS.md`.
