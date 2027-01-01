---
name: uxpeak-frontend-design
description: >-
  Use this skill when designing, reviewing, or building frontend UI/UX screens,
  mobile or web flows, forms, cards, filters, onboarding, empty/error states, or
  payment/confirmation journeys to eliminate "design theater" and elevate
  hierarchy, thumb-zone ergonomics, filter clarity, and failure-state recovery.
  Always defers to explicit project or user Master Design System tokens.
---

# UX & Frontend Design Craft

Practical, engineering-ready UI/UX principles synthesized from 15 deep UI/UX breakdown videos ([video-notes.md](./references/video-notes.md)). Focuses on structural craft, low-friction flows, transparent system states, and recovery-first design.

## Rule 0: Design System & User Spec Precedence (Non-Negotiable)

- **Explicit project tokens ALWAYS win.** Whenever the user or repository provides a Master Design System (colors, backgrounds, gradients, border radii, spacing scale, typography scale, `48px` touch targets, forbidden colors/patterns), follow those exact values without altering, approximating, or "improving" them.
- Apply the UX/UI rules below **inside** the active design system's tokens, layout grid, and surface hierarchy.

---

## 1. Design Direction, Visual Hierarchy & Geometry

- **Commit to one genre & 90/10 uniqueness:** Avoid "averaged AI slop" (generic indigo gradients, emoji clutter, stat-card soup). Design the core user flow first and prompt/build piece-by-piece rather than asking for "modern charts and icons" in one shot. Pick one coherent direction (`Quiet/Utility`, `Character/Habit`, `Atmosphere/Immersive`, `Data/Coach`, or `Loud/Expressive`), keep 90% of navigation/chrome platform-familiar, and invest custom craft into **one** signature screen or moment. Persist design tokens in a single source-of-truth file so new screens never drift.
- **Highlight ONE thing per screen (Squint Test):** Competing accents hijack attention and slow visual search. Make the primary answer/metric unmistakably largest (dropping irrelevant decimals like cents when daily/rough totals are the goal) with a small muted label above it.
- **Lock one grid, radius & concentricity:** Use consistent horizontal margins (`20px`–`24px`), `4px`/`8pt` spacing multiples, and concentric corner radii (`innerRadius = outerRadius - padding`, e.g., `24px` card with `8px` padding -> `16px` inner radius).
- **Keep text off unpredictable media:** Never overlay titles, prices, or critical numbers directly over dynamic photos where brightness varies. Place them on a structured card surface below or beside media; protect floating icon buttons over imagery with a translucent pill/circle backdrop and clear border.
- **Typography, tabular numbers & icon harmony:** Cap at 2 font families (1 readable UI sans + 1 optional display/serif for titles), use `tabular-nums` on all changing/financial numbers so digits never jitter, and match icon stroke weight and corner style (rounded vs. sharp) to the adjacent typeface. Use distinct literal icons so rows decode without rainbow category pills.
- **Keep mutable selections out of static titles:** Put quantity, selected month, or plan multipliers on the unit line or primary CTA (`Add to cart · $6.20`, `Pay ₹2,000`), not baked into the card/page heading.

---

## 2. Thumb-Zone Ergonomics, Tactile Motion & Native Primitives

- **Optimize for the "Lazy Thumb" & Safe Areas:** Place the primary action (`Save`, `Record payment`, `Continue`, `Apply`) in the bottom thumb zone or sticky bar (`>= 44pt` iOS / `>= 48dp` Android / `>= 48px` where specified), respecting notch, Dynamic Island, and home indicator safe areas.
- **Cut steps & declutter lists:** Open directly onto the primary task when one workflow dominates; replace multi-screen wizards with inline controls or a physics-based bottom sheet. Replace per-row drag handles with a single `Reorder` button that opens a dedicated reorder sheet.
- **Card vs. Compact List toggle & 1-tap presets:** Offer a lightweight view switcher for dense records, and pair 1-tap preset chips alongside manual numeric inputs.
- **Four button states & tactile feedback:** Design `idle`, `loading`, `success`, and `error` states for every primary action. Add subtle press feedback (`scale(0.97)` or physical bottom-shadow press), set `transform-origin` to the trigger element for menus/popovers, and roll changing totals *after* sheets dismiss (never while typing).
- **Intentional haptics & system accessibility:** Map distinct haptics to outcomes without buzzing every button or stacking two haptics simultaneously. Respect `prefers-reduced-motion` (freeze ambient shaders/rolling numbers), `prefers-reduced-transparency` (solidify glass), OS Dynamic Type (stack horizontal rows vertically at max size), verify WCAG contrast ratios (`>= 4.5:1` normal text, `>= 3:1` large text/UI), and ensure full keyboard navigation + visible focus rings (`focus-visible`) without auto-focus stealing screen-reader focus past the screen title. Use proven primitives (Vaul, Radix, Sonner, Motion, native pickers) instead of brittle custom drawers.

---

## 3. Forms, Smart Defaults & Multi-Constraint Filtering

- **Never start blank & use Common Region:** Pre-populate high-confidence defaults (current month, today's date, typical currency/tax) and group long forms into 3–4 bordered/shaded cards (`Client`, `Items`, `Payment`, `Notes`) instead of 20 flat fields.
- **External labels & field-matched keyboards:** Keep field labels visible above inputs (never placeholder-only). Use `numeric`/`decimal`, `email`, and `tel` keyboards with `Next` return keys, and pin the primary CTA *above* the soft keyboard.
- **Validate `onBlur` & review AI guesses:** Validate error-prone fields when the user leaves the field (`onBlur`)—never prematurely while typing and never only after submit. When natural-language quick-capture guesses fields, show a 1-tap review/confirmation step before committing financial or critical data.
- **Expose primary filters & live counts:** Surface quick-filter chips directly (`Overdue (12)`) and show live match counts inside the apply CTA (`Show 41 results`). Pair range sliders/histograms with exact numeric inputs so users don't hit empty cliffs.

---

## 4. Connective Tissue, Latency & Eliminating "Design Theater"

Polished happy-path mocks fail when real state changes happen. Maintain four guarantees:

1. **System status & latency thresholds (NN/g):** `<1s` show nothing; `1–10s` show a layout-matched skeleton (`0px` layout jump on load); `>10s` show a determinate progress bar. Confirm every mutation explicitly (`Payment recorded · ₹2,000`, `Too short to summarize`).
2. **Reversibility, undo & autosave:** Autosave edits automatically so interruptions/crashes never wipe work, surface unfinished drafts on the home screen (`Finish invoice · 2 fields left`), and provide 1-tap `Undo` toasts for accidental logs or deletions.
3. **Navigational "Connective Tissue":** Keep header landmarks, back-button positions, primary tabs, and limit banners identical across screens. Show exact metrics and reset dates (`2/2 used · Refreshes 12 Sep`).
4. **Dark-theme & privacy polish:** Match launch screen background to app theme (avoid blinding white flashes); redact/blur sensitive numbers in the OS app switcher and offer a 1-tap hide-amounts toggle for financial/private apps.

---

## 5. Worst-Case & Dead-End Design ("Service Recovery")

- **Zero dead ends:** Empty lists, `"No results"`, offline states, and errors MUST pair a plain diagnosis with an immediate next step (`Clear filters`, `Retry`, `Add first student`, `Contact support`).
- **Actionable failure details:** Never display generic `"Something went wrong"` or `"Login failed"`. State **what failed**, **why**, and provide a **one-tap recovery button** inline.
- **Stress-test before finishing:** Verify every screen under **empty data**, **offline/airplane mode**, **validation failure**, and **mid-flow interruption**.

---

## 6. Onboarding, Paywalls & Ethical Psychology

**Apply:**
- **Give Before You Ask & Outcome Copy:** Screen 1 must repeat the entry promise and sell the *user outcome* (not feature lists). Offer `Continue as guest` or deliver 1 real "wow" moment (e.g., completed first artifact or mini-lesson) before requiring signup or payment; replace harsh red `"Discard progress"` buttons with `"Later"`.
- **The Echo Rule & Goal Gradient:** Credit already-completed steps (`20%` complete) and visibly echo every onboarding answer onto the generated plan and paywall—cut any question that never echoes.
- **Transparent Paywalls & Peak-End Wins:** Show a clear trial timeline with exact dates (`Today: full access`, `Day 5: reminder`, `Day 7: charged`), anchor annual vs. weekly pricing clearly, and celebrate *the user's* win (`Paid off!`) rather than your own app milestone. For AI companions/assistants, expose an editable memory log and turn messy brain-dumps into *one* clear next step.

**Strictly Exclude (Dark Patterns):**
- **No "Slot Machine" variable rewards or gambling loops** in utility, education, finance, or admin tools.
- **No "Bottomless Pit" infinite traps** or fabricated social proof/reviews.
- **No fake urgency, fake scarcity, or deceptive countdowns.**

---

## Quick Pre-Ship UI/UX Checklist

- [ ] Master Design System tokens (colors, gradients, radii, spacing, `48px` targets) preserved verbatim?
- [ ] One clear hero focus per screen (squint test), concentric radii (`outer - padding`), `tabular-nums` on dynamic numbers, matching icon/font geometry?
- [ ] External field labels, field-matched keyboards, `onBlur` validation, autosave, and `1–10s` layout-matched skeletons?
- [ ] Primary CTA comfortable in thumb zone and above soft keyboard; 4 button states (`idle/loading/success/error`) + `Undo` on accidental actions?
- [ ] Reduced motion, reduced transparency, WCAG contrast, keyboard navigation / `focus-visible`, Dynamic Type max-size stacking, and screen-reader title focus verified?
- [ ] Every empty, offline, loading, and failure state gives exact reason + recovery action (no dead ends)?
- [ ] Nav bar, back buttons, and status pills consistent from Screen 1 to Screen N; onboarding answers echo on plan/paywall?

---

## When Not to Trigger

- Do not trigger for backend APIs, database schemas, auth/RLS rules, or security threat modeling (route to `appsec-threat-audit`).
- Do not trigger for pure accessibility/performance line-by-line code audits without design or flow changes (route to `web-design-guidelines`).
- Do not trigger for screen-recorded product demo videos or Remotion rendering (route to `app-demo-video` or `remotion-render`).

---

## Companion Skills & Credits

- **`web-design-guidelines`** ([../web-design-guidelines/SKILL.md](../web-design-guidelines/SKILL.md)) — Official Web Interface Guidelines audit skill by **Vercel Labs** ([vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills)). Use alongside this skill for line-by-line accessibility, focus-state, performance, and UX compliance reviews.
