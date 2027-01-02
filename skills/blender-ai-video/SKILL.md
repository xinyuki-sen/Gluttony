---
name: blender-ai-video
description: >-
  Builds Blender-assisted AI video workflows: low-poly 3D blocking as camera and
  motion references for AI video generators, smooth handheld camera keyframing,
  FBX asset recovery, image-sequence rendering, and VSE assembly within its
  boundaries. Use when planning, capturing, or assembling 3D-reference AI video
  content, or when asked about Blender camera smoothing, motion references, or
  video sequencer editing. Not for app UI demos or Remotion renders.
metadata:
  version: "1.0.0"
  status: active
  last_reviewed: "2027-01"
  cluster: communicate
---

# Blender AI Video

Guarantee: every AI video generation run starts from a verified low-poly 3D
reference — correct asset indexing, enforced motion invariants, no wasted
credits.

## Steps

0. **Check local Blender first:** Run `Get-Command blender -ErrorAction SilentlyContinue` (and check `C:\Program Files\Blender Foundation` on Windows). If absent and the goal is a 3D app/device showcase, fail fast to `@remotion/three` (see "When Not to Trigger").
1. **Block low-poly first:** Build barebones low-poly geometry in Blender
   (never dense foliage/props) for AI reference scenes — dense scenes generate
   slowly and crash generators. The AI model renders fine surface detail from
   2D visual anchors (character sheets, location stills, voice samples).
2. **Record camera & motion:** Capture the camera path in real time with Walk
   Navigation + Auto Keying (recipe below), or script motion with explicit
   physics invariants.
3. **Verify before spending credits:** Check every input index matches its
   label (`Video 1` = Blender camera path, `Image 1..N` = character sheets /
   location stills, audio clips), confirm the `.blend` is saved, and confirm
   the MCP bridge is enabled (`Edit > Preferences > System > Network > Allow
   Online Access` + `Enable MCP Bridge`).
4. **Generate & inspect:** After generation, inspect frames for contact
   violations (foot sliding, floating limbs) before re-running.
5. **Assemble within VSE boundaries:** Use Blender's Video Sequencer only for
   what it is good at (see VSE Boundaries); hand dialogue/audio/green-screen
   work to a dedicated NLE.
6. **Verify:** Run the Verification checklist; report frame count, asset index
   mapping, and any regeneration decisions.

## AI Pipeline Rules

- **Low-poly blocking:** Reference geometry stays barebones; detail belongs to
  the AI generator + 2D anchors, not the 3D scene.
- **Asset-index mapping is checked, not assumed:** Every image index matches
  its label before generation. A wrong index burns credits silently.
- **Save before MCP:** Never trigger generation/renders with an unsaved
  `.blend`.
- **Enforce physics/motion invariants in prompts and scripts:** State contact
  rules explicitly — e.g., "lock the planted foot to the ground until
  push-off; lean the torso forward; swing arms opposite the legs; inspect
  frames for foot sliding." Frame-by-frame verification catches what prompts
  miss.

## Blender Recipes

- **Smooth handheld camera:** Bind Walk Navigation to `Shift+F`, enable Auto
  Keying, press `Space` + `Shift+F` (add `G` for ground-following steadycam),
  insert `Available` (`I`) keyframes at start/end frames, run `Sample
  Keyframes` (`Shift+Alt+O`), then hold `Alt+O` (`Smooth Keys`).
- **FBX texture recovery:** After importing an FBX asset pack, always run
  `File > External Data > Find Missing Files` pointing at the asset folder.
- **Render budget split:** Viewport preview ~60 samples; final render ~150.
  `Eevee` for fast non-refractive previews, `Cycles` for reflections/GI.
- **Image sequence → MP4:** In Video Sequencer, `Add > Image Sequence` →
  select all frames → match `Frame End` to the frame count → `MPEG Video` /
  MP4 (`N > Video > Reverse Frames` for reversed playback).

## VSE Boundaries

- **Use VSE for:** assembling 3D renders, image sequences, simple cuts (`K`),
  fades (right-click), fine scrubbing (`Shift`).
- **Never use VSE for:** fast-paced dialogue editing, green-screen
  compositing, audio FX (no source-monitor in/out preview, laggy playback, no
  reverb). Route those to a dedicated NLE.

## Verification

- **Pre-generation:** `.blend` saved · MCP bridge enabled · asset-index
  mapping checked.
- **Post-render:** frame count matches expectation · spot-check frames for
  foot sliding / contact violations.
- **Assembly:** VSE used only for renders/image sequences/simple cuts.
- Report: what was generated, the asset mapping used, frames inspected, and
  any regeneration decisions.

## When Not to Trigger

- App UI product demos or screen-captured promo videos → route to `app-demo-video`.
- Remotion composition rendering/export → route to `remotion-render`.
- Pure 2D AI video with no Blender 3D reference stage.
- No Blender installed locally and the goal is a 3D app/device showcase (not character or world blocking) → use `@remotion/three` with beveled `ExtrudeGeometry` phones, curved `CylinderGeometry` glass carousels, and `shadowMaterial` instead (see `app-demo-video`'s remotion-ffmpeg.md §4).
- Code structure/review tasks → route to `code-craft`.

## References

- Full pipeline notes + source video list: [references/pipeline-notes.md](./references/pipeline-notes.md)
- Trigger evals: [references/eval_set.json](./references/eval_set.json)