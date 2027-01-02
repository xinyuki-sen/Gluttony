# Pipeline Notes — blender-ai-video

Raw material extracted from 9 tutorial videos (transcripts analyzed
2027-01-02; video files deleted after extraction). Source YouTube IDs listed
under Video Topics.

## Video Topics

| ID | Topic | Length |
| --- | --- | --- |
| `iQv86gNp434` | 1-Day Blender 3D: KitBash3D/FBX import, `Find Missing Files`, 80mm camera framing, 3-point lighting, basic rigging (`In Front`, `X-Axis Mirror`, `Automatic Weights`), Mixamo | 6:35 |
| `bFLz7TZIVvo` | AI 3D coding / Blotshot vs. Blender: code-driven 3D scenes, explicit physics/motion rules (foot-locking against sliding, frame-by-frame verification) | 8:49 |
| `a7qyW1G350g` | Quick smooth camera movements: real-time camera recording with Walk Navigation (`Shift+F`) + Auto Keying + Gravity (`G`), then `Sample Keyframes` (`Shift+Alt+O`) + `Smooth Keys` (`Alt+O`) | 9:51 |
| `OO6J2w_FBnE` | Claude + Blender MCP: Blender as low-poly 3D camera/motion reference paired with 2D visual anchors (character sheets, location stills, voice samples) fed into AI video generators (Seedance 2.5 / Higgsfield) | 22:31 |
| `vMgV_Us8CnY` | Cinematic AI videos (MCP reference workflow, companion video) | 7:09 |
| `JsiP0sY9ADQ` | Image sequence to video in 30s: Video Sequencer `Add > Image Sequence`, `Frame End`, `MPEG Video`, `Reverse Frames` | 0:37 |
| `gHBnw46GvGM` | Everything Blender can do: feature map — Geometry Nodes, Cycles vs. Eevee, Compositor, Grease Pencil, Rigify/Drivers/Shape Keys, baking shaders for external engines | 12:49 |
| `XhekYq3qxGg` | Editing in Blender VSE: practical limits (`K` cut, right-click `Fade`, `Shift` fine scrubbing) vs. why dedicated NLEs win for dialogue/audio/green-screen | 18:21 |
| `Q71phShxo5k` | Editing in Blender VSE (companion video) | 12:17 |

## Full Extracted Rule Set

### A. AI + Blender 3D Reference Pipeline

1. **Low-poly blocking first:** When using Blender as an AI video reference,
   prompt/build barebones low-poly geometry (never dense foliage/props) so
   scenes generate fast and don't crash. Let the AI video model render fine
   surface detail from 2D visual anchors.
2. **Verify asset-index mapping before generating:** When passing `Video 1`
   (Blender camera path) + `Image 1..N` (character sheet, location still) +
   audio voice clips to an AI video generator, explicitly verify every image
   index matches its label before spending credits.
3. **Save `.blend` before MCP generation/renders** and verify Blender MCP is
   enabled (`Edit > Preferences > System > Network > Allow Online Access` +
   `Enable MCP Bridge`).
4. **Enforce physics/motion invariants in 3D scripts/prompts:** Explicitly
   require contact & motion rules (e.g., "lock planted foot to ground until
   push-off; lean torso forward; swing arms opposite legs; inspect frames for
   foot sliding").

### B. Camera, Lighting, Rigging & VSE Rules

5. **Smooth handheld camera in seconds:** Bind Walk Navigation to `Shift+F`,
   enable Auto Keying, press `Space` + `Shift+F` (+ `G` for ground-following
   steadycam), insert `Available` (`I`) keyframes at start/end frames, run
   `Sample Keyframes` (`Shift+Alt+O`), then hold `Alt+O` (`Smooth Keys`).
6. **FBX texture recovery:** Always run `File > External Data > Find Missing
   Files` pointing to the asset folder after importing FBX packs.
7. **Render budget split:** Keep viewport preview samples low (~60), final
   render samples higher (~150); use Eevee for fast/non-refractive previews
   and Cycles for reflections/GI.
8. **Image sequence → MP4:** In Video Sequencer, `Add > Image Sequence` →
   select all frames → match `Frame End` to frame count → `MPEG Video` / MP4
   (use `N > Video > Reverse Frames` if reversed).
9. **Blender VSE boundary:** Use VSE only for assembling 3D renders, image
   sequences, or simple cuts (`K`); do not use it for fast-paced dialogue
   editing, green-screen compositing, or audio FX (no source-monitor in/out
   preview, laggy playback, no reverb).

## Review Notes (draft skill)

- After ~3 real uses, record which recipes are used repeatedly and which
  failure modes actually occur; move dead rules out.
- Keep generic Blender trivia out of SKILL.md (novelty test); strengthen
  AI-pipeline-specific rules with hard-won lessons.