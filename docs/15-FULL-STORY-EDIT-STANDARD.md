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
python tools/last-hours/render/patch_numfonts.py render_<key>.py   # Luckiest Guy numbers, Montserrat small lines, master -> F:/LastHours_exports
# one script per file chains all of it: examples/the-last-hours/31_cartoon_network/rebuild.sh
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

## Working tips (Cartoon Network build, 29 Nov)
- Word keys must match **whisper's spelling**: numbers come back as digits ("24", "$300", "82"), so key `(line, "24")`, not `"twenty|four"`. `render keys` lists MISSING cues.
- Video clips as card backgrounds: extract `E##_zframe.png` and use the rid `"E##"` (P() skips the mp4 and finds the png).
- `NMAP` on a US-wide view renders almost black: use a city clip + a `list` overlay instead.
- `NOFACE = {"B24"}` in the shots file skips the face guard for a photo where it hits a false face; frame it by hand (`z`, `c0`).
- Whisper adds ghost tails ("Thanks for watching!", "you") on some lines: cut them in vo_words.json.
- Re-voicing ONE line: edit vo_tts.txt, delete `lines/l####.wav`, re-run vo_chatterbox.py, then `fix_one_line_times.py <line>` (re-times all lines from the silence gaps, whispers only that line) so hand-fixed captions survive.
- Previews: the owner's phone only gets files ≤ 30 MB: also export `PHONE_*.mp4` (640 px, crf 30, maxrate 105k, 64k audio ≈ 26 MB for 22 min).
- Logos for TV shows/networks: Commons `cslogo.py` + `csdl.py`; when a Commons SVG renders as a blank shape (Adult Swim, Netflix) draw the wordmark as a text sticker.
