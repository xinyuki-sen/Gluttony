# Remotion Composition & FFmpeg Assembly

## 1. Stage Assets in `public/`

Remotion's `staticFile()` resolves relative to `public/`. Stage logos, `audio/`, `sfx/`, `screens/`, and `recordings/` into `public/` before rendering. On Windows PowerShell where `.ps1` execution is disabled, invoke `npm.cmd` and `npx.cmd`, and run `npx.cmd remotion browser ensure` if the headless shell is not yet installed.

## 2. Format A: Guided Walkthrough (30 fps)

Wrap each recorded clip in a branded presentation layer instead of showing raw full-bleed browser chrome:

- **Outer Canvas:** `1920x1080` @ `30 fps` with `brand.backgroundGradient`.
- **Device/Window Frame:** Centered `88%` width (`borderRadius: 16px`, `0 24px 60px rgba(0,0,0,0.45)`) for desktop, or a split-screen layout with a role badge/caption on the left and a rounded mobile bezel on the right.
- **Load-Flash Trim & Audio Sync (No FFmpeg Required):** Pass `startFrom={Math.round(0.6 * fps)}` to `<OffthreadVideo>` to skip Playwright's initial page-load flash, and mount `<Audio src={staticFile(scene.audioPath)} />` inside each `<Sequence>`.
- **Dynamic Zoom/Pan & Captions:** Use `interpolate()` + `spring()` on `transform: scale(...) translate(...)`, and render bottom-third pill captions using `scene.caption` (never `ttsText`).

```bash
npx remotion render src/index.ts DemoVideo out/demo-final.mp4
```

## 3. Format B: Launch Film (60 fps)

For a fast, no-VO hero promo (20–25s @ `60 fps`), structure the composition around discrete `<Sequence>` beats driven by a central constants/beat-map file, pairing 2× Retina static screenshots (`DSF: 2`) with procedural zero-license SFX (`pop.wav`, `click.wav`, `whoosh.wav`, `hit.wav`) and background music faded in/out with `interpolate()`.

## 4. Optional 3D Device Mockups with Three.js (`@remotion/three`)

1. **Install packages** (pin `@react-three/fiber@^8` for React 18 compatibility):
   ```bash
   npm install @remotion/three three @types/three @react-three/fiber@^8
   ```
2. **Apply texture color-management & sharpness fixes:**
   Without these three settings, UI textures look washed-out and blurry under 3D lighting and tone mapping:
   ```tsx
   const texture = useLoader(THREE.TextureLoader, staticFile(textureUrl));
   useMemo(() => {
     texture.colorSpace = THREE.SRGBColorSpace; // prevents washed-out gamma
     texture.anisotropy = 8;                    // keeps text sharp at oblique angles
   }, [texture]);

   // Disable tone mapping on the screen plane so UI whites stay true #FFFFFF
   <meshBasicMaterial map={texture} toneMapped={false} />
   ```
   Pair with 2× Retina static screenshots from Playwright Mode B (`DSF: 2`).
3. **Render with an explicit WebGL backend:**
   ```bash
   npx remotion render src/index.ts LaunchFilm out/launch-final.mp4 --gl=angle
   ```
   *(If `--gl=angle` fails in a GPU-less container, use `--gl=swiftshader`.)*

## 5. Audio Mixing & Ducking with FFmpeg

Combine the concatenated voiceover track (`audio/vo-full.wav` or `.mp3`) with background music (`audio/bgm.wav` or `.mp3`) ducked to `12%` volume and faded out cleanly at the end:

```bash
ffmpeg -y \
  -i out/demo-visual.mp4 \
  -i audio/vo-full.mp3 \
  -i audio/bgm.mp3 \
  -filter_complex "\
    [2:a]volume=0.12,afade=t=out:st=DURATION_MINUS_2:d=2[bgm]; \
    [1:a][bgm]amix=inputs=2:duration=first:dropout_transition=2[aout]" \
  -map 0:v -map "[aout]" \
  -c:v copy -c:a aac -b:a 192k \
  out/demo-final.mp4
```

Replace `DURATION_MINUS_2` with `(totalDurationSec - 2)` from `ffprobe`.

## 6. Quick Concatenate (If Skipping Remotion)

If you already have polished clips from **OpenScreen** or **Recordly**, concatenate them with `ffmpeg`:

```bash
# files.txt contains: file 'recordings/scene-01.mp4' (one per line)
ffmpeg -f concat -safe 0 -i files.txt -c copy out/demo-visual.mp4
```

## 7. De-AI-ify Motion Graphics (Anti-Slop Polish Checklist)

Generic "AI motion" tells come from default styling habits. Before calling any composition finished, verify:

- **Hairlines over heavy borders:** prefer `1px` hairline dividers and layered soft shadows (tight `0 1px 2px` + wide `0 8px 24px` at low alpha) over `4px` borders or neon glows.
- **Bezier travel arcs:** moving elements (orbs, icons, highlighters) follow Bezier loop arcs that bow at the outer edge; perfect circles and straight-line paths read as synthetic.
- **Synced text reveals:** when text rides a circular path (`<textPath>`), sync the `<clipPath>` to the orb's `x` so the reveal tracks the motion instead of lagging or leading it.
- **Overlapped cross-dissolves:** transition scenes with `12–14`-frame overlapping opacity dissolves (`interpolate()` pairs); hard cuts and 4–6-frame fades read as template transitions.
