---
name: app-demo-video
description: >-
  End-to-end workflow to plan, capture, narrate, compose, and verify polished
  product demo videos for web and mobile apps. Combines AI scriptwriting and
  storyboard.json planning, Playwright automated UI capture (or OpenScreen/Recordly
  manual capture), local kokoro-onnx voiceovers, and Remotion + FFmpeg assembly.
  Use when the user asks to create a product demo, launch video, feature
  walkthrough, or automated screen-recorded promo video for an app.
license: MIT
compatibility: Node.js 18+, Python 3.9+ (kokoro-onnx, soundfile, numpy), Playwright, Remotion (optional @remotion/three, FFmpeg)
metadata:
  version: "1.3.0"
  status: active
  last_reviewed: "2027-01"
  spec: "agentskills.io"
---

# App Demo Video Pipeline

Create studio-quality product demo videos by pairing **real app UI capture** (never AI-hallucinated UI) with **AI scripting, local voiceover, programmatic motion, and automated assembly**.

## Choose the Deliverable Format

| Format | Length / FPS | Audio | Capture Mode | Best For |
| :--- | :--- | :--- | :--- | :--- |
| **Guided Walkthrough** *(default)* | 55–90s @ 30 fps | `kokoro-onnx` VO + optional BGM | Live Playwright `recordVideo` (`DSF: 1`) | Onboarding, role tours, feature explanations |
| **Launch Film** | 20–25s @ 60 fps | Procedural BGM + SFX (no VO) | Static 2× Retina PNGs (`DSF: 2`) | Hero promos, landing pages, beat-driven cuts |

## Choose the Capture Mode

1. **Automated Web Capture (Default for Web Apps):** Use Playwright to drive live user flows (`deviceScaleFactor: 1` for video; `deviceScaleFactor: 2` for static screenshots used in 3D mockups). Best for reproducible demos that update as the UI evolves.
2. **Manual Polished Capture (Flutter / Mobile / Desktop):** Record flows manually using an open-source auto-zoom recorder (**OpenScreen**, **Recordly**, or **Capptivo**), then feed the exported clips into Step 4 for voiceover, branding, and assembly.

---

## Step 1: Inspect the App & Draft `storyboard.json`

1. Read the project's routes, screens, and user guides (if present) to identify 3–4 high-impact user flows (or 5–7 visual beats for a launch film).
2. Draft a tight **55–90 second** narrative arc (Hook → 3–4 focused scenes → Outcome & CTA) or a **20–25 second** 60 fps launch beat sheet.
3. Write `storyboard.json` following [storyboard-schema.md](./references/storyboard-schema.md). Include `ttsText` alongside `narration` whenever brand names or acronyms need phonetic hints for TTS, keeping real spelling in `narration` and `caption`.
4. **Pause for user sign-off** on the script and scene list before generating audio or recording.

---

## Step 2: Generate Voiceover / Audio & Measure Exact Timings

Generate narration **before** finalizing scene durations so visuals never clip or rush speech:

1. Generate one audio stem per scene (`audio/scene-01.wav`, etc.) using **`kokoro-onnx` + `soundfile`** (runs locally on CPU with no PyTorch or system `espeak-ng` required) or another preferred TTS (ElevenLabs, OpenAI TTS, Gemini TTS, `edge-tts`).
2. Feed `scene.get("ttsText") or scene["narration"]` into TTS so captions stay cleanly spelled.
3. Measure exact duration directly in Python (`len(samples) / sample_rate`), falling back to `ffprobe` for pre-recorded files:
   ```bash
   ffprobe -v error -show_entries format=duration -of csv=p=0 audio/scene-01.wav
   ```
4. Store raw speech length in `audioDurationSec` and update `durationSec = round(audioDurationSec + 0.8, 2)` in `storyboard.json` (breathing room for transitions).
5. **Procedural SFX/BGM (optional):** For zero-license launch-film audio with zero downloads, synthesize short UI cues (`pop.wav`, `click.wav`, `whoosh.wav`, `hit.wav`) and background music (`bgm.wav`) using `numpy` + `soundfile`.

---

## Step 3: Capture UI Footage or 2× Retina Screenshots

- **Live Video (Automated Playwright):** Follow [playwright-capture.md](./references/playwright-capture.md). Start a local Node `http` static server on `127.0.0.1:0`, inject `initDemoCursor`, and keep **`deviceScaleFactor: 1` with `viewport` matching `recordVideo.size`** to prevent partial-frame gray padding.
- **Static Screenshots (Launch Film / 3D Textures):** Capture PNGs in a separate context with **`deviceScaleFactor: 2`** (no `recordVideo`) so UI textures in 3D mockups stay razor-sharp.
- **Manual:** Have the user record each scene in **OpenScreen** / **Recordly** / **Capptivo** and place clips in `recordings/scene-01.mp4`, etc.
- **Test Accounts & Synthetic Data Only:** Always use dedicated test accounts and made-up/synthetic data during capture—never record real user data, production credentials, API keys, or personal emails/phone numbers.

---

## Step 4: Compose & Render (Remotion + optional FFmpeg)

Follow [remotion-ffmpeg.md](./references/remotion-ffmpeg.md) to:
1. Stage logos, `audio/`, `sfx/`, `screens/`, and `recordings/` into `public/` so Remotion's `staticFile()` resolves them cleanly.
2. Wrap raw captures in a **Remotion** composition (`<Sequence>` per scene, `<OffthreadVideo startFrom={Math.round(0.6 * fps)}>` to skip load flashes, dynamic zoom/pan keyframes, synced captions, and `<Audio>` per stem). For 3D tilting/rotating device mockups, apply the Three.js color-management fixes (`SRGBColorSpace`, `toneMapped={false}`, `anisotropy = 8`) in [remotion-ffmpeg.md](./references/remotion-ffmpeg.md).
3. Render `out/demo-final.mp4` (pass `--gl=angle` or `--gl=swiftshader` when using `@remotion/three`; use `npm.cmd`/`npx.cmd` on Windows PowerShell if `.ps1` execution is disabled). Optionally mix ducked background music via FFmpeg.
4. Before presenting, run the **De-AI-ify polish checklist** ([remotion-ffmpeg.md](./references/remotion-ffmpeg.md) §7): hairlines over heavy borders, Bezier travel arcs, synced `clipPath` reveals, 12–14-frame overlapping dissolves.

---

## Verification

Always run these checks before presenting the final video:

1. **Stream & duration check:**
   ```bash
   ffprobe -v error -show_format -show_streams out/demo-final.mp4
   ```
   Confirm `1920x1080`, `30` or `60` fps, `aac` audio stream present, and total duration matches `storyboard.json` or the launch beat sheet. If `ffprobe` isn't in `PATH` (common on Windows without a system FFmpeg install), use Remotion's bundled binary at `node_modules/@remotion/compositor-*/ffprobe.exe`.
2. **Visual spot-check:** Extract 4–6 keyframes (`ffmpeg -i out/demo-final.mp4 -vf fps=1/15 out/thumb-%02d.png`) or use `read_file` with `VideoOptions` (`ContentLayers: ["frames"]`, `FPS: 0.2`) for a full-timeline pass to verify full-bleed framing (no gray padding), accurate sRGB UI colors on 3D screens, text legibility, and caption placement.
3. **Transition-seam check:** Re-inspect 2–4 second windows around every scene cut at `FPS: 2–4` (`ContentLayers: ["frames"]`) — a 0.2 fps pass misses 10-frame overlaps and sub-0.3s blinks at seams.
4. **Audio check:** Inspect the muxed MP4 with `ContentLayers: ["audio"]` — not standalone stems — to confirm VO/BGM balance, SFX placement, music-drop alignment, and a clean fade-out with no abrupt end cut.

---

## When Not to Trigger

- Do not trigger when the user only wants to export, render, or pass props to an existing Remotion composition (route directly to `remotion-render`).
- Do not trigger for static screenshots, single UI mockups, or frontend layout/UX implementation (route to `uxpeak-frontend-design`).
- Do not trigger for recording flows against production user data or live customer accounts; synthetic/test data only.

---

## Companion Skills & Credits

- **`remotion-render`** ([../remotion-render/SKILL.md](../remotion-render/SKILL.md)) — Official Remotion rendering skill from [remotion-dev/skills](https://github.com/remotion-dev/skills) (Remotion License). Use it alongside Step 4 for `npx remotion render` flags, input props, license key handling, and still/OpenTimelineIO exports.
