# Stack Rules — code-craft

Per-stack conventions applied during review/rework. SKILL.md rules win on
conflict; project config (ruff.toml, eslint.config, rustfmt.toml, tsconfig)
always wins over this file.

## Python

- Layout: package with `__init__.py` re-exporting the public API; modules
  under 500 lines; one module per concept.
- Imports: stdlib → third-party → local (isort order via ruff).
- Errors: specific exception types; no bare `except:`; raise with actionable
  messages (what failed, how to fix).
- Types: annotate public functions; `TypedDict`/dataclasses over loose dicts
  at module boundaries.

## JavaScript / TypeScript

- TS strict assumed: no `any` — `unknown` + type guards; non-null `!` only
  after an explicit check.
- Modules: named exports over default (unless the framework requires default);
  barrel files only at package roots.
- Async: no floating promises — `await` or explicitly handle; no `async`
  without `await` unless required by an API signature.
- Plain JS files: JSDoc on public exports when no types exist.
- Ambient `.d.ts` JSX shims (e.g., `r3f.d.ts` for `@react-three/fiber`): add
  `{ ignores: ["**/*.d.ts"] }` to `eslint.config.mjs` so
  `@typescript-eslint/no-empty-object-type` doesn't fail lint on shim files.

## HTML / CSS

- Semantic HTML5: `header/nav/main/section/article/button`; `<button>` for
  actions, `<a>` for navigation.
- Accessibility floor: labels for inputs, alt text, visible focus styles,
  contrast ≥ 4.5:1 (full audit → `web-design-guidelines`).
- CSS file order: custom properties → base → layout → component → utility.
- No inline styles (frame-interpolated animation code excepted — see SKILL.md);
  no ID selectors for styling; variables for repeated values (colors, spacing,
  radii).

## Rust

- Crate layout: folder-per-module; keep `lib.rs` a thin re-export surface.
- Errors: `thiserror` for libraries, `anyhow` for apps/binaries; no
  `unwrap()`/`expect()` outside tests and provably-impossible cases (with a
  reason string).
- Ownership: prefer borrowing; clone only with a comment justifying the cost.
- `cargo clippy` warnings are treated as review findings, not noise.