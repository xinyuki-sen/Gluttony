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
    "path": "audio/bgm.mp3",
    "volume": 0.12
  },
  "scenes": [
    {
      "id": "scene-01",
      "type": "title-card",
      "durationSec": 4.5,
      "headline": "Manage Everything in One Place",
      "subheadline": "Built for teams, teachers, and parents",
      "narration": "Meet Skyore — the simplest way to keep teachers, parents, and admins in sync.",
      "audioPath": "audio/scene-01.mp3"
    },
    {
      "id": "scene-02",
      "type": "browser-capture",
      "durationSec": 12.0,
      "url": "http://localhost:3000/dashboard",
      "narration": "From the teacher dashboard, you can post updates and track attendance in seconds.",
      "audioPath": "audio/scene-02.mp3",
      "recordingPath": "recordings/scene-02.webm",
      "caption": "Post updates & track attendance in seconds",
      "actions": [
        { "atSec": 1.0, "action": "moveAndClick", "selector": "[data-testid='new-post-btn']", "zoom": 1.35 },
        { "atSec": 3.5, "action": "type", "selector": "textarea[name='message']", "text": "Science fair projects are due Friday!" },
        { "atSec": 7.0, "action": "moveAndClick", "selector": "button[type='submit']", "zoom": 1.2 }
      ]
    }
  ]
}
```

## Guidelines

- Keep `narration` to **12–20 words per 5–8 seconds** (~140 words/minute).
- Limit `zoom` to `1.15–1.5` so UI context remains understandable.
- Use `data-testid` or stable ARIA selectors in `actions` rather than brittle CSS classes.
