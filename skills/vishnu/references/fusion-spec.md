# Skill Composition & Fusion Specification (`vishnu`)

Rules for merging two or more `SKILL.md` packages into a single conflict-free, `agentskills.io`-compliant skill without instruction dilution or mode bleed.

---

## 1. Precedence Ladder (Deterministic Tie-Breaker)

When rules from composed skills conflict, resolve them strictly in this order:

1. **Safety, Security & Privacy:** Read-only audit constraints, secret/PII exclusion, and non-destructive defaults always win over build/capture steps.
2. **Project Design System & Hard Invariants:** Explicit project tokens (e.g., `uxpeak` Rule 0) and explicit user constraints override generic skill defaults.
3. **Spec & Budget (`vishnu`):** Single valid YAML frontmatter, `< 200` lines ideal (`< 500` max), and valid relative `./references/` links.
4. **Output Format:** Replaced by a single **Unified Output Contract** at the end of the fused skill.

---

## 2. Mode Isolation & Phase Gates

Never run conflicting execution modes (e.g., `write` vs. `read-only` vs. `render`) in the same phase.

- **Directed Ordering:** Derive phase order from `CONNECTIONS` (`from → to`).
- **Explicit Exit Gate:** Insert a mandatory gate between phases:
  - *After a `write` phase:* Freeze all file edits before entering a `read-only` audit phase.
  - *Inside a `read-only` phase:* Report findings with `file:line` evidence and severity; only re-enter `write` mode if explicitly approved.
- **Data Isolation:** When a `render` / capture phase (e.g., Playwright) follows a `write` or `read-only` phase, require synthetic/test accounts and forbid capturing real credentials or production PII.

---

## 3. Required Fused `SKILL.md` Structure

1. **Single YAML Frontmatter:** Strip individual `---` headers and emit **one** `agentskills.io` v1 block (`name`, merged `description` triggers, `metadata.fused_from`).
2. **`## Precedence & Boundaries`:** Declare Scope Isolation, Hard Invariants, and the Precedence Ladder.
3. **`## Sequential Phases`:** Numbered `Phase 1`, `Phase 2`, ... with explicit `Mode` (`write` | `read-only` | `render`) and an **Exit Gate** between phases.
4. **`## Unified Output Contract`:** One consolidated deliverable format at the end so phases do not emit competing report styles.
5. **`## When Not to Trigger`:** Preserved non-trigger boundaries to prevent over-triggering.

---

## 4. Budget & Compact Mode

- **Optimal (`≤ 200` lines):** Full fused instructions are safe for direct use.
- **Heavy (`> 200` lines):** Enable **Compact Mode** — strip redundant examples, generic boilerplate, and duplicate background prose while keeping every hard invariant, phase gate, and output contract intact.
