# Storyboard Schema (`storyboard.json`)

Use a single `storyboard.json` as the source of truth shared between scripting, TTS generation, Playwright capture, and Remotion rendering.

## Structure

```json
{
  "title": "App Name — Product Demo",
  "resolution": { "width": 1920, "height": 1080, "fps": 30 },
  "brand": {
    "accentColor": "#2563EB",
    "backgroundGradient": "linear-gradient(135deg, #0F172A 0%, #1E293B 100%)"
  },
  "music": {
    "path": "audio/bgm.wav",
    "volume": 0.12
  },
  "scenes": [
    {
      "id": "scene-01",
      "type": "title-card",
      "durationSec": 4.5,
      "headline": "Manage Everything in One Place",
      "subheadline": "Built for modern teams",
      "narration": "Meet Acme — the simplest way to keep your team in sync.",
      "ttsText": "Meet Ack-me — the simplest way to keep your team in sync.",
      "caption": "Acme — Keep your team in sync",
      "audioPath": "audio/scene-01.wav",
      "audioDurationSec": 3.7
    },
    {
      "id": "scene-02",
      "type": "browser-capture",
      "durationSec": 12.0,
      "roleBadge": "For Admins",
      "url": "http://localhost:3000/dashboard",
      "narration": "From the dashboard, you can post updates and track KPIs in seconds.",
      "ttsText": "From the dashboard, you can post updates and track K-P-Is in seconds.",
      "audioPath": "audio/scene-02.wav",
      "audioDurationSec": 11.2,
      "recordingPath": "recordings/scene-02.webm",
      "caption": "Post updates & track KPIs in seconds",
      "actions": [
        { "atSec": 1.0, "action": "moveAndClick", "selector": "[data-testid='new-post-btn']", "zoom": 1.35 },
        { "atSec": 3.5, "action": "type", "selector": "textarea[name='message']", "text": "Q1 review deck is ready!" },
        { "atSec": 7.0, "action": "moveAndClick", "selector": "button[type='submit']", "zoom": 1.2 }
      ]
    },
    {
      "id": "scene-05",
      "type": "outro-card",
      "durationSec": 5.0,
      "headline": "Acme",
      "subheadline": "Get started in minutes.",
      "narration": "Try Acme today and ship faster together.",
      "audioPath": "audio/scene-05.wav",
      "audioDurationSec": 4.2
    }
  ]
}
```

## Field Reference

| Field | Required | Notes |
| :--- | :--- | :--- |
| `durationSec` | Yes | Final scene duration (`audioDurationSec + 0.8` padding for transitions) |
| `audioDurationSec` | Optional | Raw measured speech length (`len(samples) / sample_rate` or `ffprobe`) |
| `narration` | Yes | Clean human-readable spelling for transcripts & display |
| `ttsText` | Optional | Phonetic override fed **only** to TTS (`scene.get("ttsText") or scene["narration"]`) |
| `roleBadge` | Optional | Pill label for split-screen layouts |
| `audioPath` | Yes | `.wav` (default for `kokoro-onnx`) or `.mp3` path relative to demo root |
| `recordingPath` | Per capture scene | Path to captured `.webm` / `.mp4` clip |

## Guidelines

- Keep `narration` to **12–20 words per 5–8 seconds** (~140 words/minute).
- Never feed `ttsText` into on-screen captions; captions always use real brand spelling.
- Limit `zoom` to `1.15–1.5` so UI context remains understandable.
- Use `data-testid` or stable ARIA selectors in `actions` rather than brittle CSS classes.
