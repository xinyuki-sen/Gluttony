# Automated Playwright UI Capture

Raw Playwright clicks teleport the cursor instantaneously, which looks unnatural in a demo video. Serve the app locally, inject a visible cursor overlay, use stepped mouse moves, and separate video capture (`DSF: 1`) from Retina screenshot capture (`DSF: 2`).

## 1. Pre-Capture: Verify Web Fonts & Icon Fonts

Before recording or screenshotting, confirm the app's web fonts and icon fonts actually loaded. Offline or blocked network access renders Material Symbols (or any icon ligature font) as raw ligature text (`tune`, `expand_more`, `menu`) baked into every frame:

```javascript
await page.goto(url, { waitUntil: "networkidle" });
const fontsReady = await page.evaluate(async () => {
  await document.fonts.ready;
  return document.fonts.check('24px "Material Symbols Outlined"');
});
if (!fontsReady) {
  throw new Error("Icon font failed to load — capture would bake in ligature text");
}
```

Allow network access in the capture context (or self-host/bundle the font files) so fonts resolve, and re-verify before the first `page.screenshot()` / `recordVideo` frame.

## 2. Browser Context Setup: Video (`DSF: 1`) vs Screenshots (`DSF: 2`)

Use **two separate modes** because Playwright's `recordVideo` struggles with `deviceScaleFactor > 1`, whereas static screenshots benefit from Retina sharpness:

- **Live Video Capture (`recordVideo`):** Always keep `deviceScaleFactor: 1` and match `viewport` exactly to `recordVideo.size`. Mismatching them (e.g., `deviceScaleFactor: 1.5` or `2` with a scaled `recordVideo.size`) causes Playwright to render the page into only the top-left corner of the video with gray padding.
- **2× Retina Static Screenshots (`page.screenshot`):** Use `deviceScaleFactor: 2` with no `recordVideo` option for razor-sharp UI textures in 3D device mockups and beat-driven launch films.

```javascript
// Mode A: Live video capture (1:1 native)
const videoContext = await browser.newContext({
  viewport: { width: 1920, height: 1080 }, // or mobile e.g. 390x844
  deviceScaleFactor: 1,
  recordVideo: {
    dir: "recordings/",
    size: { width: 1920, height: 1080 }
  }
});

// Mode B: 2× Retina static screenshots (crisp textures for 3D stages)
const shotContext = await browser.newContext({
  viewport: { width: 390, height: 844 },
  deviceScaleFactor: 2 // outputs 780x1688 PNG
});
```

## 3. Zero-Dependency Local Static Server

For local HTML or built web apps, serve the project root over `127.0.0.1` on an ephemeral port (`0`) so relative CSS, fonts, and assets load cleanly:

```javascript
import http from "node:http";
import fs from "node:fs";
import path from "node:path";

const MIME = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "application/javascript; charset=utf-8",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".svg": "image/svg+xml",
  ".json": "application/json",
};

function startStaticServer(rootDir) {
  return new Promise((resolve) => {
    const server = http.createServer((req, res) => {
      const urlPath = (req.url || "/").split("?")[0];
      const safePath = path.normalize(urlPath).replace(/^(\.\.[/\\])+/, "");
      const filePath = path.join(rootDir, safePath === "/" ? "index.html" : safePath);
      if (!fs.existsSync(filePath) || fs.statSync(filePath).isDirectory()) {
        res.writeHead(404);
        return res.end("Not found");
      }
      const ext = path.extname(filePath).toLowerCase();
      res.writeHead(200, { "Content-Type": MIME[ext] || "application/octet-stream" });
      fs.createReadStream(filePath).pipe(res);
    });
    server.listen(0, "127.0.0.1", () => resolve({ server, port: server.address().port }));
  });
}
```

## 4. Smooth Cursor & Click Ripple Helper

Inject this helper via `page.addInitScript(...)` so every navigation keeps the custom cursor:

```javascript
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

## 5. Deterministic Frame-by-Frame Alternative (`product-film` style)

For complex CSS/canvas animations where real-time recording drops frames, drive the app with a virtual clock (`window.seek(t)`) and capture PNG frames at 30/60 FPS, then encode with FFmpeg:

```bash
ffmpeg -framerate 30 -i frames/frame-%05d.png -c:v libx264 -pix_fmt yuv420p recordings/scene.mp4
```
