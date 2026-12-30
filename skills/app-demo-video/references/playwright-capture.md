# Automated Playwright UI Capture

Raw Playwright clicks teleport the cursor instantaneously, which looks unnatural in a demo video. Inject a visible cursor overlay, smooth cubic-bezier movement, and click ripples before recording.

## 1. Browser Context Setup

Record at crisp resolution with `recordVideo` enabled:

```javascript
const context = await browser.newContext({
  viewport: { width: 1280, height: 720 },
  deviceScaleFactor: 1.5, // Crisp 1920x1080 equivalent
  recordVideo: {
    dir: "recordings/",
    size: { width: 1920, height: 1080 }
  }
});
```

## 2. Smooth Cursor & Click Ripple Helper

Inject this helper via `page.addInitScript(...)` so every navigation keeps the custom cursor:

```javascript
// Inject a clean pointer + click-ripple element
function initDemoCursor() {
  if (document.getElementById("__demo_cursor")) return;
  const cursor = document.createElement("div");
  cursor.id = "__demo_cursor";
  Object.assign(cursor.style, {
    position: "fixed",
    width: "20px",
    height: "20px",
    borderRadius: "50%",
    background: "rgba(37, 99, 235, 0.85)",
    border: "2px solid #ffffff",
    boxShadow: "0 2px 8px rgba(0,0,0,0.35)",
    pointerEvents: "none",
    zIndex: "2147483647",
    transform: "translate(-50%, -50%)",
    transition: "transform 0.12s ease-out"
  });
  document.body.appendChild(cursor);

  window.addEventListener("mousemove", (e) => {
    cursor.style.left = `${e.clientX}px`;
    cursor.style.top = `${e.clientY}px`;
  });
  window.addEventListener("mousedown", () => {
    cursor.style.transform = "translate(-50%, -50%) scale(0.75)";
  });
  window.addEventListener("mouseup", () => {
    cursor.style.transform = "translate(-50%, -50%) scale(1)";
  });
}
```

Use Playwright's `page.mouse.move(x, y, { steps: 25 })` to glide smoothly between elements, and `await page.waitForTimeout(400)` after key clicks so viewers can read the state change.

## 3. Deterministic Frame-by-Frame Alternative (`product-film` style)

For complex CSS/canvas animations where real-time recording drops frames, drive the app with a virtual clock (`window.seek(t)`) and capture PNG frames at 30/60 FPS, then encode with FFmpeg:

```bash
ffmpeg -framerate 30 -i frames/frame-%05d.png -c:v libx264 -pix_fmt yuv420p recordings/scene.mp4
```
