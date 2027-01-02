---
name: code-craft
description: >-
  Reviews, restructures, and rewrites code into clean, optimized, non-AI-slop form.
  Use when asked to review or refactor a codebase or file, fix structural mess
  (god files, duplicated logic, inconsistent naming, dead code), or write new code
  that must meet project structure standards. Covers Python, JavaScript, TypeScript,
  HTML, CSS, and Rust. Not for security audits, UI design, or debugging-only questions.
metadata:
  version: "1.0.0"
  status: active
  last_reviewed: "2027-01"
  cluster: ship-quality-software
---

# Code Craft

Guarantee: every delivered change leaves the code more structured, smaller in
duplication, and verified by real tooling — never a blind rewrite.

## Steps

1. **Read before you touch:** Read the full file/module first. Never reorganize
   blind. Map entry points, callers, and public API before proposing changes.
2. **Audit & report:** List findings as `file:line — issue — fix` before editing.
   Classify: structure (god files, wrong file), duplication, naming, dead code,
   type/error-handling hygiene. Security findings: report + route to
   `appsec-threat-audit`; do not silently patch security logic.
3. **Rework in small safe diffs:** Apply the Structure and Anti-Slop rules below.
   Preserve public API and behavior unless the user asked to change them.
4. **Verify:** Run the stack's linters/tests (see Verification), then output the
   findings report + before/after structure summary.

## Structure Rules

- **File size:** warn at >300 lines, split at >500. One cohesive responsibility
  per file; if describing it needs an "and", split it.
- **Function ordering (top to bottom):** constants → entry point/public exports →
  main logic → private helpers. Related functions adjacent; never bury the main
  flow under 50 lines of helpers.
- **Imports:** grouped stdlib → third-party → local, alphabetical within group.
  Unused imports get deleted, never commented out.
- **Naming (per language, no exceptions):** Python `snake_case` functions/vars,
  `PascalCase` classes; JS/TS `camelCase` functions/vars, `PascalCase` types;
  Rust `snake_case` fns/vars, `PascalCase` types/traits; CSS `kebab-case` classes.
  Names say what the thing IS or DOES — no `data2`, `temp`, `doStuff2`.
- **Rule of three:** identical block repeated 2× → extract now; near-identical
  3× → extract with the shared variant parameterized.

## Anti-Slop Rules (hard bans)

- No commented-out dead code, no unused variables/exports, no `TODO` stubs in
  delivered code (TODOs only when the user explicitly defers work).
- No speculative abstraction: no factory, wrapper, or interface with a single
  implementation. Extract on repetition, not on fantasy.
- No magic numbers: named constants at module top.
- Type/error hygiene per stack: TS — no `any` (use `unknown` + narrowing);
  Python — no bare `except:`, catch the specific exception; Rust — no `unwrap()`
  in library code paths (use `Result`/`?`; `expect()` only with a reason string;
  tests excepted).
- HTML/CSS — semantic elements over `<div>` soup; classes over ID selectors for
  styling; no `!important` unless overriding third-party CSS. No inline `style=`
  attributes in standard markup — **exception:** frame-interpolated animation code
  (e.g., Remotion compositions) where `transform`/`opacity`/`width` are computed
  per frame; there, extract repeated *static* style objects into constants or
  components instead.
- Comments explain WHY, never restate WHAT. No banner-comment noise
  (`// ====== Section ======`) unless the file genuinely needs wayfinding.

## Stack Quick Reference

Full per-stack conventions (import order, error patterns, CSS organization,
crate layout): [references/stack-rules.md](./references/stack-rules.md).

## Verification

Run what exists for the stack; report every command and its result:

| Stack | Commands |
| --- | --- |
| Python | `ruff check .` · `ruff format --check .` · `pytest` (if tests exist) |
| JS/TS | `eslint .` · `tsc --noEmit` (TS) · `prettier --check .` |
| Rust | `cargo fmt --check` · `cargo clippy` · `cargo test` |
| HTML/CSS | `prettier --check .` |

Final output must contain: (1) findings table `file:line — issue — fix`,
(2) before/after file-structure summary, (3) commands run + pass/fail.
If a check fails after rework, fix it before declaring done.

## When Not to Trigger

- Security audits, threat modeling, auth/RLS review → route to `appsec-threat-audit`.
- UI/UX design or accessibility audits → route to `uxpeak-frontend-design` / `web-design-guidelines`.
- Debugging-only questions ("why is this broken?") with no structural change requested.
- Demo videos or rendering → route to `app-demo-video` / `remotion-render`.

## Rules & Constraints

- Always read the whole file before restructuring it.
- Never change public API or behavior during a structure pass unless asked.
- Never leave the repo with a failing check that your changes caused.
- Prefer the smallest diff that achieves the structure; no drive-by rewrites
  of untouched code.
- Project config (ruff.toml, eslint.config, rustfmt.toml, tsconfig, design
  tokens) always wins over this skill's defaults.