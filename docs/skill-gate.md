# Skill Intake Gate

Every skill in Gluttony competes for startup index tokens and maintenance attention. A skill must earn its slot before it is added to `skills/`.

---

## The Novelty Test

Ask one question before writing a single line:

> **"Would a competent model produce the same result WITHOUT this skill?"**

If **yes** → the skill is generic filler. Do not add it (or delete it).

A skill only earns its place if it encodes at least one of:
- **Your preferences** ("in my repos, use Drizzle not Prisma, because…")
- **Your constraints** (your design tokens, your stack, your team's non-negotiable rules)
- **A procedure the model wouldn't run on its own** (verify X, check Y, cite Z)
- **A hard-won lesson** (a mistake you kept making until you wrote it down)

---

## Intake Gate Checklist

All **6** tests must pass before a new skill is committed:

| # | Test | Pass Condition |
| :--- | :--- | :--- |
| 1 | **Repetition** | Have I hit this problem **≥ 3 times**? |
| 2 | **Durability** | Will I still need it when models get 2× better? (Skills encoding "how to code" die; skills encoding "my choices" survive.) |
| 3 | **Triggerability** | Can I write **3 concrete trigger prompts** AND **3 non-trigger prompts**? |
| 4 | **Cluster fit** | Does it slot into an existing cluster in [cluster-map.md](./cluster-map.md), or genuinely justify a new one? |
| 5 | **Verifiability** | Does it end in something checkable (a test, a citation, a diff), not vibes? |
| 6 | **Novelty diff** | Run the task with and without the skill — is the output meaningfully different? |

---

## `eval_set.json` Policy (Uniform — No Exemptions)

Every non-vendored skill must include `references/eval_set.json` with **≥ 3** positive (`"should_trigger": true`) and **≥ 3** negative (`"should_trigger": false`) trigger cases. Both `validate_skill.py` and `scripts/repo-checks.py` fail (`ERROR`) when it is missing or malformed.

- **Negative cases are the valuable ones:** model each one on a prompt that belongs to a *sibling skill* (routing), not just an unrelated request — they document the skill's boundaries in machine-checkable form.
- **Vendored skills** (with `CREDITS.md` or `metadata.vendored: true`) are exempt.
- The former `GRANDFATHERED_NO_EVAL` list is **empty** (all original skills authored eval sets in Jan 2027); the mechanism remains in `repo-checks.py` for rare future grace periods.

---

## Candidate Skill Intake Template

Copy and fill this out before scaffolding `skills/<skill-name>/`:

```markdown
## Candidate Skill: `<skill-name>`
- **Cluster:** <meta-authoring | ship-quality-software | ship-good-ui | communicate | new (justify)>
- **Problem repeated (≥ 3×):**
- **What fails without this skill (Novelty diff):**
- **Durable choices / constraints encoded:**
- **Verification step at the end:**
- **3 Should-Trigger prompts:**
  1.
  2.
  3.
- **3 Should-Not-Trigger prompts (and where they route):**
  1.
  2.
  3.
- **Overlap check:** < 30% overlap with existing skills? (If > 30%, merge instead.)
```

---

## Status Policy (No Decorative Labels)

The `metadata.status` field has exactly **two** meaningful values in Gluttony's tooling:

| Status | Meaning | Tooling behavior |
| :--- | :--- | :--- |
| `active` | Passed the intake gate; in service | Bundled into `dist/`, counted toward the 15-skill cap, synced to agents |
| `deprecated` | Retired via the 90-day rule or quarterly audit | Excluded from `dist/`, not counted toward the cap, kept on disk for history |

Rules:

1. **A skill enters the repo as `active`, only after passing the full intake gate above.** Quarantine happens *before* entry, not after — there is no probationary status.
2. **Do not use `draft` or any other value.** `bundle.py` and `repo-checks.py` only act on `deprecated`. A label no tool honors is a false signal — worse than no label.
3. **Lifecycle:** `active → deprecated` (90-day no-use rule, quarterly audit). Reactivation (`deprecated → active`) requires renewed use found at audit time.
