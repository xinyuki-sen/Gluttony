# Contributing to Gluttony

Thanks for contributing! Every skill in `skills/` follows the open [`agentskills.io`](https://agentskills.io) v1 specification enforced by [`vishnu`](./skills/vishnu/SKILL.md).

## Skill-Authoring Workflow

1. **Scaffold**
   - Create `skills/<skill-name>/SKILL.md` where `<skill-name>` is lowercase with single hyphens (`^[a-z0-9]+(-[a-z0-9]+)*$`) and matches `name:` in frontmatter.
   - Start from [`skills/vishnu/references/skill-template.md`](./skills/vishnu/references/skill-template.md).
   - Write `description` in **third person**, stating both **what** the skill does and **when** to trigger it (~50–100 words recommended).
   - Keep `SKILL.md` under **200 lines** ideal (500 max). Move bulky tables/schemas into `references/` and deterministic checks into `scripts/`.

2. **Add Trigger Evals (Recommended)**
   - Add `references/eval_set.json` with balanced positive (should-trigger) and negative (should-not-trigger) prompts per [`skills/vishnu/references/eval-and-validation.md`](./skills/vishnu/references/eval-and-validation.md).

3. **Validate**
   - Run the validator on your skill (or all skills):
     ```bash
     python skills/vishnu/scripts/validate_skill.py skills/<skill-name>
     ```
     Or on Windows for all skills:
     ```powershell
     powershell -ExecutionPolicy Bypass -File scripts/validate-all.ps1
     ```

4. **Rebuild the Bundle**
   - Regenerate [`dist/INDEX.md`](./dist/INDEX.md) and [`dist/gluttony-pack.md`](./dist/gluttony-pack.md) (CI checks that `dist/` is up to date):
     ```bash
     python scripts/bundle.py
     ```

5. **Commit & Open a PR**
   - Include your `skills/<skill-name>/` changes and the updated `dist/` files.
   - If you're adding a **vendored** third-party skill, keep it in its own folder with `CREDITS.md` and its upstream license file (`LICENSE.md` / `LICENSE.txt`)—do not mix non-MIT upstream text into MIT-licensed files.
