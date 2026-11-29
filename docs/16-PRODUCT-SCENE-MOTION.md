# 16 · 3D editing style: the DEFAULT for every reel (approved 29 Nov 2026)

**This is our house reel style, called "3D editing style".** Use it on EVERY reel by default, without being asked and without any trigger phrase. The owner said (29 Nov 2026): don't wait for me to ask, this is how all our reels look. Any part of a reel that shows a product, system, app, chat or numbers becomes a 3D scene like this. Never fall back to inset screens on paper.

He approved this on the Qyas video (`02_videos/7th_video_qyas.mp4`, screens 0:11–0:25). It came from studying two @abdaal.dev Shorts frame by frame:
- `youtube.com/shorts/TiL917TqRwg`: the app demo
- `youtube.com/shorts/NpT4LHsi2V8`: gold captions and the outro card

He said the result was «عظيم».

## The look

| Part | Rule |
|---|---|
| Stage | One full-frame 1080×1920 scene for the whole product stretch (several lines), not an inset box on paper. Deep teal-green radial gradient, 3 slow-drifting blurred glow blobs (green, gold, faint cobalt), a faint 90 px grid masked to the centre, and a vignette. |
| Browser window | The real light-mode screenshot sits inside a browser frame: traffic lights, a URL pill (`app.<product>.app/...`), radius 26, a big soft shadow. It enters tilted in 3D (rotateX ~24°, rotateY ~−16°, blur 16 px, from below), settles to a small tilt (~5°) and keeps drifting slightly. It leaves to the left with blur. |
| Camera | Auto-fit and ease (0.55 s, cubic) onto the rect being talked about. The zoom is capped at 1.45. Never cut a target at an edge. |
| Highlight = POP-OUT | No green rectangles. The target region is copied (CSS background crop of the same screenshot), lifted out (scale 1.06, translateZ), and given a **gold ring** `#E9C46A` plus glow and shadow. The rest of the page dims with `rgba(6,28,23,.5)`. |
| Labels | One white chip pill at the top (y≈230): a green icon tile (inline SVG, **never emoji**, since headless Edge draws emoji as boxes) plus a bold title and a grey sub-line. It changes per beat with a blur-out / blur-in. |
| Phone | A phone mockup (radius 70, dynamic island) for anything the customer sees: QR scan (a standee with a real QR, the camera brackets lock on, a yellow link pill, tap, then the form opens and the stars fill), or a lock screen with an SMS notification, then an e-mail notification (each pops with the gold ring). |
| Ending | When the next piece is another graphic, hold 0.3 s past the line and dissolve straight into it. **Never cut back to the face for a second in between**, and no transition whoosh there. |

## Hard rules (from his feedback the same day)
0. **Scene ↔ face = HARD CUT** at a sentence boundary. A dissolve ghosts the graphics over his face and he sees it as a flicker. Between two graphics, dissolve is fine.
0b. **Screen recordings: record WITHOUT their baked-in camera** (demo_kit `NOCAM=1 node record.mjs` → `rec_flat/`), so the full app incl. the sidebar shows. The scene does its own gentle zoom (≤1.12), right-anchored so the sidebar stays in frame. Window-to-window changes happen in place (blur out / blur in), never sliding sideways: a slide plus the recording's own pan read as left-right shaking.
1. **No flicker.** The page dim must never drop between two highlights. Use `dim = max(envelopes)`, held up through gaps under 0.6 s. Each pop has its own element (two, alternating), and the outgoing one fades in 0.2 s, clipped to the window. Check: per-frame luminance with no single-frame spike (≥8 both sides).
2. **Few, varied SFX.** One sound per real action (~12 in 14 s): swoosh (window in), click (real clicks only), whoosh (to the phone), bell (SMS), pop (e-mail / live), swoosh (window back). Never click+pop on the same beat, and no hover clicks.
3. Light-mode screenshots only, and keep every number and label real. Placeholder customer names are generic («المجمع الطبي»).

## Pipeline (tools in `tools/personal-brand-reel/product-scene/`)
1. Copy `scene_template_qyas.html` into `batch/anim/<name>.html`. Edit `B` (the beat starts, i.e. the old screen times relative to the first line), `SHOTS`, `FOC` (camera rects), `POPS`, `CUR`, `CLK`, `CH` (chips) and `window.EV`.
2. Render with `run_scene.sh`. It renders in chunks of 70 frames (one long Edge run stalls), runs `badf.js` to find garbage frames and re-renders them with ±1 neighbours, then packs a `qtrle` .mov with alpha. `render.js` decodes all images and waits 2 rAF + 80 ms before each capture. **Don't use CSS blur on the page image**, because the raster can't keep up and the frames come out white or half-drawn.
3. Config: remove the `screen` keys of the covered lines. On the first line, put `"scene2": ["<name>", -0.04, 0]` (comp.js ignores it).
4. Pass 1: `NOCAPS=1 LOWMEM=1 node comp.js <video> <batch>/<video>/<video>_pass1.mp4` (no captions).
5. Pass 2: `node pass2.js <video> <name> <start> <out.mp4>`. This overlays the .mov with `-itsoffset` (feeding the PNG sequence through `setpts` dropped the last 0.6 s and, inside comp.js, deadlocked ffmpeg), mixes the scene SFX, then burns the captions on top.
6. Verify: a contact sheet at 2 fps, a luminance spike scan, a check that the scene runs right up to the next graphic, and volumedetect (peak about −1.4 dB). Then send.

Keep the finals unversioned in `02_videos`. Before restyling approved videos, copy them to `07_workspace/backup_before_scene_<date>/`.
