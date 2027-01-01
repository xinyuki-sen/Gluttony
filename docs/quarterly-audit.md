# Quarterly Skill Audit Ritual

Run this audit once per quarter (takes ~15 minutes) to prevent skill sprawl and instruction drift.

---

## Step 1: Generate the Audit Report

```bash
python scripts/audit-report.py
```

Review each skill's status, line count, days since last git change, cluster, and active count vs. the 15-skill cap.

---

## Step 2: Score Each Active Skill

Ask these 4 questions for every non-deprecated skill:

1. **Did I use it this quarter?** (Triggered in real work, not just kept "just in case".)
2. **Does the base model handle it natively now?** (Has model capability absorbed the skill's rules?)
3. **Does it overlap >30% with another skill?** (Especially within the same cluster.)
4. **Has it drifted generic?** (Accumulated filler rules instead of concrete constraints/checks.)

---

## Step 3: Decision Rules

| Signal | Action |
| :--- | :--- |
| Unused for ~90 days, might still be needed later | **Deprecate** (`metadata.status: deprecated`), then run `python scripts/bundle.py` |
| Model now does it natively without prompting | **Kill** (deprecate for one quarter, or delete if clearly obsolete) |
| Overlaps >30% with a sibling skill | **Merge** unique rules into the stronger skill and deprecate the duplicate |
| Used regularly, but >200 lines or noisy | **Tighten** (move examples/tables to `references/`, cut generic prose) |
| Used regularly, lean (<200 lines), high signal | **Keep** as-is |
