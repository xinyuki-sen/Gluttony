---
name: app-demo-video
description: >-
  End-to-end workflow to plan, capture, narrate, compose, and verify polished
  product demo videos for web and mobile apps. Combines AI scriptwriting and
  storyboard.json planning, Playwright automated UI capture (or OpenScreen/Recordly
  manual capture), AI voiceover generation, and Remotion + FFmpeg assembly.
  Use when the user asks to create a product demo, launch video, feature
  walkthrough, or automated screen-recorded promo video for an app.
---

# App Demo Video Pipeline

Create studio-quality product demo videos by pairing **real app UI capture** (never AI-hallucinated UI) with **AI scripting, voiceover, programmatic motion, and automated assembly**.

## Choose the Capture Mode

1. **Automated Web Capture (Default for Web Apps):** Use Playwright to drive live user flows, inject smooth cursor/click effects, and export clean 1080p/4K clips. Best for reproducible demos that update as the UI evolves.
2. **Manual Polished Capture (Flutter / Mobile / Desktop):** Record flows manually using an open-source auto-zoom recorder (**OpenScreen**, **Recordly**, or **Capptivo**), then feed the exported clips into Step 4 for voiceover, branding, and assembly.

---

## Step 1: Inspect the App & Draft `storyboard.json`

1. Read the project's routes, screens, and user guides (if present) to identify 3–4 high-impact user flows.
2. Draft a tight **60–90 second** narrative arc:
   - **Hook (0–10s):** Problem statement + product title card.
   - **Walkthrough (10–65s):** 3–4 focused scenes showing real UI interactions (one clear action per scene).
   - **Outcome & CTA (65–80s):** Key benefit + call to action.
3. Write `storyboard.json` following [storyboard-schema.md](./references/storyboard-schema.md).
4. **Pause for user sign-off** on the script and scene list before generating audio or recording.

---

## Step 2: Generate Voiceover & Measure Exact Timings

Generate narration **before** finalizing scene durations so visuals never clip or rush speech:

1. Generate one audio file per scene (`audio/scene-01.mp3`, etc.) using the user's preferred TTS (ElevenLabs, OpenAI TTS, Gemini TTS, or `edge-tts`).
2. Measure each clip's exact duration with `ffprobe`:
   ```bash
   ffprobe -v error -show_entries format=duration -of csv=p=0 audio/scene-01.mp3
   ```
3. Update each scene's `durationSec` in `storyboard.json` to `audioDuration + 0.8s` (breathing room for transitions).

---

## Step 3: Capture UI Footage

- **If Automated (Playwright):** Follow [playwright-capture.md](./references/playwright-capture.md) to run the local/staging app, smooth cursor movement, highlight clicks, and record each scene at `1920x1080` (or `1280x720` @ 2x DPR).
- **If Manual:** Have the user record each scene in **OpenScreen** / **Recordly** / **Capptivo** and place clips in `recordings/scene-01.mp4`, etc.
- **Test Accounts & Synthetic Data Only:** Always use dedicated test accounts and made-up/synthetic data during capture—never record real user data, production credentials, API keys, or personal emails/phone numbers.

---

## Step 4: Compose & Render (Remotion + FFmpeg)

Follow [remotion-ffmpeg.md](./references/remotion-ffmpeg.md) to:
1. Wrap raw captures in a **Remotion** composition with gradient/brand background, rounded device frame, dynamic zoom/pan keyframes on click targets, intro/outro cards, and synced captions.
2. Render the video track, then mix the per-scene voiceover stems + subtle background music (ducked to ~12% volume) via FFmpeg into `out/demo-final.mp4`.

---

## Step 5: Verify the Output

Always run these checks before presenting the final video:

1. **Stream & duration check:**
   ```bash
   ffprobe -v error -show_format -show_streams out/demo-final.mp4
   ```
   Confirm `1920x1080`, `30` or `60` fps, `aac` audio stream present, and total duration matches `storyboard.json`.
2. **Visual spot-check:** Extract 4–6 keyframes (`ffmpeg -i out/demo-final.mp4 -vf fps=1/15 out/thumb-%02d.png`) and inspect them with `read_file` to verify text legibility, framing, and caption placement.

---

## When Not to Trigger

- Do not trigger when the user only wants to export, render, or pass props to an existing Remotion composition (route directly to `remotion-render`).
- Do not trigger for static screenshots, single UI mockups, or frontend layout/UX implementation (route to `uxpeak-frontend-design`).
- Do not trigger for recording flows against production user data or live customer accounts; synthetic/test data only.

---

## Companion Skills & Credits

- **`remotion-render`** ([../remotion-render/SKILL.md](../remotion-render/SKILL.md)) — Official Remotion rendering skill from [remotion-dev/skills](https://github.com/remotion-dev/skills) (Remotion License). Use it alongside Step 4 for `npx remotion render` flags, input props, license key handling, and still/OpenTimelineIO exports.
