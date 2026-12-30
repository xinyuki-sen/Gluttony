# Remotion Composition & FFmpeg Assembly

## 1. Remotion Composition Pattern

Wrap each recorded clip in a clean, branded presentation layer instead of showing raw full-bleed browser chrome:

- **Outer Canvas:** `1920x1080` with `brand.backgroundGradient`.
- **Device/Window Frame:** Centered `88%` width, `borderRadius: 16px`, subtle drop shadow (`0 24px 60px rgba(0,0,0,0.45)`), optional macOS-style traffic-light header bar.
- **Dynamic Zoom/Pan:** Use Remotion's `interpolate()` + `spring()` on `transform: scale(...) translate(...)` driven by the `zoom` timestamps in `storyboard.json`.
- **Synced Captions:** Render bottom-third pill captions (`rgba(15, 23, 42, 0.85)` backdrop, crisp white sans-serif text) using the `caption` field per scene.

Render the visual track (or full composition) with:
```bash
npx remotion render src/index.ts DemoVideo out/demo-visual.mp4
```

## 2. Audio Mixing & Ducking with FFmpeg

Combine the concatenated voiceover track (`audio/vo-full.mp3`) with background music (`audio/bgm.mp3`) ducked to `12%` volume and faded out cleanly at the end:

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

## 3. Quick Concatenate (If Skipping Remotion)

If you already have polished clips from **OpenScreen** or **Recordly**, concatenate them with `ffmpeg`:

```bash
# files.txt contains: file 'recordings/scene-01.mp4' (one per line)
ffmpeg -f concat -safe 0 -i files.txt -c copy out/demo-visual.mp4
```
