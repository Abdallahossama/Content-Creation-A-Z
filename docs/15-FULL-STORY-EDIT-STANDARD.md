# The "Full Story" edit standard (Omar Qany vibe) — owner-approved 27-29 Nov 2026

Applies to every Last Hours "Full Story" video (studios, companies, biographies: DreamWorks, Pixar, Cartoon Network and
everything after). It replaces the noir documentary look for these files. Each rule below came from an owner correction;
details and reasons in `the-last-hours/LEARNINGS_2026-11-27.md` §7-10 and `docs/memory/`.

## Render pipeline (in this order)
```
python build_render_saddam.py <key>              # engine from examples/the-last-hours/17_gaddafi_last_day/render_gaddafi17.py
python patch_<key>.py   render_<key>.py          # Noah host, end screen (ENDL), file-specific
python tools/last-hours/render/patch_toon.py   render_<key>.py   # TOON poster/logo cards, side captions next to Noah, no grain/badges/tags
python tools/last-hours/render/patch_audio.py  render_<key>.py   # gentle VO chain + music levels
python tools/last-hours/render/patch_faces.py  render_<key>.py   # face guard on every Ken Burns photo
python tools/last-hours/render/patch_caps.py   render_<key>.py   # caption style A
# + swap the number fonts (COND -> Luckiest Guy) as in examples/.../29_dreamworks_revenge/render_dw29.py, final path -> F:/LastHours_exports
render_<key>.py qa <times>   ->  fix  ->  render_<key>.py all 6  ->  preview (854p, 112-128k audio)  -> send to owner
```

## Visuals
| Rule | How |
|---|---|
| **Show what we talk about.** Every film/show/studio named in the VO gets a card at that word. | `TOON(rid, num=, sub=, red=)` keyed `(line, "word")` |
| **Full movie posters**, sharp (1500 px), not crops, not logos. | IMP Awards `impget.sh` (`<year>/posters/<slug>[_verN]_xlg.jpg`); Wikipedia posters are 380 px = blurry |
| **No women** on any poster (hard rule). Pick the version without women (character posters of the male lead); if impossible, paint her slot out with the poster's own background (Shrek cast poster); else use the title logo (Commons `cslogo.py`/`csdl.py`). | Check every poster on a contact sheet |
| TV shows / studios without posters: title logo sticker (white fill if black, dark outline) on a bright sky (`toon_sky.jpg`), or a male character cut-out + logo combo. | `X<name>_combo.png` |
| **Faces in frame** — never centre a portrait so the head falls off. | `patch_faces.py` (OpenCV Haar, re-aims the move); audit the changed shots |
| No text over text: drop list/typecenter/under/nameplate overlays on the same moment as a TOON or COUNTER card. | QA sheet |
| Noah (host avatar) waving/talking: captions **beside** him, never over his face. | `draw_caps_side` |

## Text
| Element | Style |
|---|---|
| Bottom captions | Montserrat ExtraBold 62, white, 7 px black outline, blurred drop shadow, **spoken word yellow** (255,214,0), no box, shrink to 84% width |
| Captions beside Noah | Montserrat ExtraBold 70, up to 3 lines |
| Big numbers / dates on cards | Luckiest Guy (thumbnail font) 170, 10 px outline, green (+) / red (loss) |
| Small line under numbers | Montserrat ExtraBold 44 |
| Fonts | `F:/thumbkit/fonts/` (Montserrat-ExtraBold, Montserrat-Black, Poppins-ExtraBold, LuckiestGuy) — all OFL/Apache, free |

## Audio
- Voice: Chatterbox, cleaned gently (soxr 48k, HP 70, -2 dB @250, +1.5 dB @3k, de-esser 0.2, 2:1 comp, limiter). **No exciter/treble** (= robotic).
- Hook: calm track (**Eternity**) only for the cold open (~20 s, to `tl(3)`), then switch. **No electronic/synth hook** (Darkling, Son Of A Rocket = "disco").
- All other beds **12 dB** under the old levels. Master ≈ -15.5 LUFS.
- When taste is unclear send 35 s A/B clips of the opening, not whole renders.

## Delivery
- Preview ≤ 30 MB reaches the owner's phone; bigger only shows in the desktop app.
- Re-uploads: owner drags the master into Studio; we fill details + schedule; ask before deleting the old video.
