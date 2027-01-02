# Cluster Map & Sprawl Governance

Gluttony enforces a **hard cap of 15 active skills** (`scripts/repo-checks.py`). Every active skill must belong to a named cluster.

> **Source of truth:** Machine-readable cluster assignments live in `CLUSTER_MAP` inside `scripts/repo-checks.py` (shared with `scripts/audit-report.py`). Keep this document aligned as the human-facing map.

---

## Current Clusters

| Cluster | Purpose | Active Skills |
| :--- | :--- | :--- |
| **`meta-authoring`** | Author, validate, and benchmark skills | `vishnu` |
| **`ship-quality-software`** | Threat modeling, AppSec, code craft/restructuring, and adversarial verification | `appsec-threat-audit`, `code-craft` |
| **`ship-good-ui`** | UI/UX craft, design tokens, and web guidelines compliance | `uxpeak-frontend-design`, `web-design-guidelines` *(vendored)* |
| **`communicate`** | Product demo capture, scripting, Remotion rendering, and Blender AI video pipelines | `app-demo-video`, `remotion-render` *(vendored)*, `blender-ai-video` |

---

## Rules

1. **Cluster required:** Every new skill must declare its cluster in `CLUSTER_MAP` (`scripts/repo-checks.py`). CI fails if an active skill has no cluster entry. Creating a brand-new cluster requires explicit justification in the PR.
2. **Merge over add (>30% overlap):** If a candidate skill overlaps more than ~30% in scope or triggers with an existing skill, fold the new rules into the existing skill (or its `references/`) instead of adding a new folder.
3. **Hard cap (15 active skills):** If adding a skill would exceed 15 non-deprecated skills, deprecate or merge an existing skill first.

---

## Deprecation Policy (90-Day Rule)

Skills not triggered or used in ~90 days should be **deprecated**, not deleted, so history and links stay intact while keeping startup context lean:

1. **Deprecate:** Set `status: deprecated` under `metadata:` in `skills/<skill-name>/SKILL.md`:
   ```yaml
   metadata:
     status: deprecated
   ```
   `scripts/bundle.py` automatically excludes deprecated skills from `dist/INDEX.md` and `dist/gluttony-pack.md`, and `scripts/repo-checks.py` excludes them from the 15-skill active cap.
2. **Reactivate:** Change `status: deprecated` back to `status: active` (or remove the override) and re-run `python scripts/bundle.py`.
3. **Delete:** Only remove a skill folder if it has been deprecated for a full quarter with zero need to revive it.
