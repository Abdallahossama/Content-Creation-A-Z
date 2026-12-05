# Everything learned on 27 Nov 2026 (The Last Hours)

One long working day: Vice City finished, the Omar Qany "Full Story" format adopted (DreamWorks, Pixar, Cartoon Network), thumbnails rebuilt three times, the queue rescheduled. Each rule below came from a real mistake or an owner correction.

---

## 1. Thumbnails

### 1.1 What the owner wants: Omar Qany's look, literally
- Noah **big and centred** (30-50% of the frame), serious or shocked face.
- The studio's **famous characters around him**, all **behind** him, **no white borders**, mirrored **2 + 2** (back-outer + front-inner per side). Fill the bottom corners; empty space reads as "unfinished".
- The **studio logo in the middle** with the words split around it: `THE FULL | logo | STORY` (his "القصة | logo | الكاملة").
- **Layer order (owner):** city photo -> sky (gradient, clouds, stars, moon) -> **big explosion behind Noah's back** -> characters -> Noah -> logo + words.
- **No date tag** in the top-left (owner found "PIXAR 1986-2006" confusing).
- Bright, busy, colourful. Dark noir thumbnails with paper photo cards were rejected as "ugly, not catchy".
- **Font:** tested Anton / Luckiest Guy / Lilita One / Bangers on the same thumbnail; picked **Luckiest Guy** (Google Fonts, Apache, free commercial) for cartoon topics. Research agreed: bold, condensed, thick outline, readable at phone size; Anton/Bebas Neue for serious topics.
- Script: `brand/thumbs_pop/make_omar3.py` (+ `make_omar.py`, `make_omar2.py` helpers). Run: `TFONT=F:/thumbkit/fonts/LuckiestGuy-Regular.ttf python make_omar3.py`.

### 1.2 Copyright decision (owner, 27 Nov)
- Studio characters and logos are allowed **in thumbnails only**; the owner accepts the takedown risk (Omar takes the same risk). The **videos stay copyright-safe** (no clips, posters, characters, logos, studio signs).
- Still **no female characters**, **never anything over Noah's face**.

### 1.3 Getting character images
- Fandom wiki CDN (static.wikia.nocookie.net) answers scripts with a Cloudflare "Just a moment" page. **Do not bypass it.** Downloading through the owner's Chrome via JS was **denied by the permission classifier**: stop there and ask the owner to save big renders by hand.
- en.wikipedia infobox images work through the API (`tools/last-hours/thumbs/wikiimg.py`), but:
  - `prop=pageimages` skips non-free images: parse the infobox `image =` field instead.
  - Many pages give **posters, logos or title cards** (Johnny Bravo, Ed Edd n Eddy, Ratatouille, Megamind): check every file by eye before use.
  - Character lists hold the good SVGs (e.g. "List of The Amazing World of Gumball characters" -> `Gumball Watterson.svg`, rendered at 1000 px through `iiurlwidth`).
  - **429 rate limits** after a busy day: sleep 15-20 s between files, retry 429s after 60 s.
- **Never** use real-life statue photos of characters (the Toy Story park statues looked "very bad").
- Real explosion: Commons "Fireball pretty - Flickr - Focal Intent" (CC BY 2.0) on black, **screen-blended** so the black disappears. A drawn (procedural) fireball looked like a flat orange blob.

### 1.4 Cut-outs and lighting ("pop")
- Noah from a ChatGPT scene melts into it and reads as AI: cut him out (`rembg`, `isnet-general-use`), blur (3 px) + darken (0.62) the scene, enlarge him 1.14x, warm back-glow behind the head, blue->orange rim light (`brand/thumbs_pop/make_pop.py`).
- The avatar PNGs carry a faint alpha haze: threshold alpha (<40 -> 0) and **pad the image before any glow/MaxFilter**, or the glow is clipped into a visible rectangle.
- A thin logo (Pixar's serif wordmark) vanishes: crop to the letters (drop "ANIMATION STUDIOS"), thicken with `MaxFilter(9)`, white fill + dark outline.
- Collage panels from ChatGPT are ~830x310 and cut the hat: ask for **full-size single images**.

### 1.5 A/B tests vs. what the owner sees
- While a Test & Compare runs, Studio and the owner's own view keep **option 1 (the old thumbnail)**. The owner thought our update "didn't stick". If the owner wants a change **visible**, set it directly (end the test: report -> New test -> Continue deletes it, close the dialog, upload the thumbnail, Save). Done for 9 videos on 27 Nov.

---

## 2. YouTube Studio operations (Chrome)
- **Schedule date:** the date field is a calendar. Open the visibility panel (`Edit video visibility status`), click the date field, then click the day cell inside `div.calendar-month` for the right month (JS), `Done`, `Save`. Typing the date into the input does not stick. Verify in the content list.
- **Captions:** publishing fails while the video is processing; retry ~40 min later from Languages -> Edit subtitles -> Publish.
- **End screen:** the "Search your videos" list may never load. Paste the video URL into **"Search videos from other channels"**, which finds your own video. Drag elements onto the drawn slots of the Noah end card; set each element's start to when the card fades in (24:36:15 on Vice City), not the default.
- Big video files (5+ GB) cannot go through `file_upload` (<10 MB): the owner drags them into Studio.

---

## 3. Research and scripts (Qany "Full Story" format)
- Workflow: analyse his video in full (transcript + frames) -> research agent fact-checks every date/number and writes `research.md` (with a SCRIPT FIXES table + DO-NOT-SAY list) and `assets.md` -> script -> voice.
- His videos had 6-9 factual errors each (helicopter, not plane; Shrek 2001, not 2002; first **Best Animated Feature** Oscar, not first animation Oscar; "Disney refused to buy DreamWorks" unsupported). Never copy his claims unchecked.
- Swap Middle-East asides for US ones (Smash Mouth "All Star" named not played, Nickelodeon penguins show, Seinfeld's bee suit at Cannes).
- LESSONS 6 again: **no backstory block after the cold open**; drop context one line at a time inside a countdown.
- **Mid-video ask** (rule 29 Oct) must be in every script at a cliffhanger, 60-80% in, as its own line: "Before I open the next page: this channel is still new, so if this file has you hooked, a like and a subscribe really help. And tell me in the comments, [question]. Now, back to the file." If the file is already voiced, **append** it to an existing line so no line index shifts, and add a `midask` shot keyed on `(line, "before|open")`.
- Length: 3,400 words ~ 22 min at the Chatterbox pace (~2.6 words/s incl. pauses). Owner wants 20+ minutes.
- Research agents can be stopped by a session end: resume with SendMessage, ask them to **save research.md first**.

## 4. Voice (Chatterbox)
- Never beside a render (out of memory). Queue the next VO to start when the render prints its exit line.
- Fixing lines after voicing: keep a copy of `vo_tts.txt`, edit, **delete only the changed `lines/l####.wav`**, re-run `vo_chatterbox.py` (it re-voices missing lines and re-joins). `fix_lines.py gen` segfaulted on model load: the resumable runner is the reliable path.
- Respell hard names in `vo_tts.txt` only (Meledandri -> Mel-eh-dan-dree, Farquaad -> Far-kwahd, Quibi -> Kwib-ee, Catmull -> Cat-mull, Iger -> Eye-ger); map them back in `CAPFIX`.
- Whisper: strip hallucinated tails ("Bye", "you", "Thanks for watching") and fix brand words ("ASUMNIST TV" -> AwesomenessTV) directly in `vo_words.json`; most "low scores" are just digits vs. words.

## 5. Render
- `build_render_saddam.py <key>` + `patch_<key>.py` (Noah host, pops, end screen). End card: `ENDL` = the line where the card starts; if "subscribe" and "thanks" are on different lines use `wt(ENDL + 1, "subscrib")` and `wt(ENDL + 2, "thanks")`.
- Before rendering, contact-sheet every risky photo: **logos and signs** (Shrek and Xbox backdrops, "DreamWorks" letters on the Glendale gate, "Walt Disney Studios" wall sign, ABC tower logo) -> swap or crop. Jobs' 1984 Macintosh photo shows a **drawing of a woman on the screen**: always cover it.
- `NMAP(view)`: the third value is the **view width** (bigger = wider). 6.5-9.5 zoomed into ocean; 30 shows the California coast with both pins.
- After the render, run `render_<key>.py qa t1 t2 ...` on the risky moments and fix before the full re-render.
- **Disk:** D: hit 0 GB free and the final join failed. Masters now go to `F:/LastHours_exports/` (render `final` path patched); Vice City master moved there too. Clean D: before the next big render.

## 6. Schedule set on 27 Nov (22:00 Cairo)
Sat 28 Nov Vice City · Wed 2 Dec DreamWorks · Sat 5 Dec Pixar · Wed 9 Dec Cartoon Network · Sat 12 Dec Göring · Wed 16 Dec Alcatraz 1946 · Sat 19 Dec Indianapolis · Wed 23 Dec Cole & Roe · Sat 26 Dec Flannan.

Shorts (teasers, after their long video, one a day, original clock time kept): Göring 13-15 Dec · Alcatraz 1946 17-19 Dec · Indianapolis 20-23 Dec · Cole & Roe 24-27 Dec · Flannan 28 Dec. Cyclops Shorts 28-29 Nov unchanged. Lesson: when long videos move, move their teaser Shorts too (Studio > Content > Shorts).

## 7. Audio (28-29 Nov owner feedback)
- "Music too loud, voice low quality": hook track at the old level for the cold open only (~20 s, to `tl(3)`), then a new track; every other bed 7 dB lower (~-25 dB under the voice).
- "Voice sounds robotic": an exciter/treble boost on 24 kHz Chatterbox audio invents fake highs = metallic. Use the gentle chain only: `soxr 48k, highpass 70, -2 dB @250 Hz, +1.5 dB @3 kHz (wide), deesser 0.2, 2:1 compressor, limiter` (`_tools/patch_audio.py`).
- "Hook music like a disco": no electronic/synth tracks in the hook (Darkling, Son Of A Rocket). Owner picked **Eternity** (calm) from 35 s A/B tests of the opening.
- When taste is unclear, send short A/B clips of the opening instead of re-rendering whole videos.

## 8. "Show the viewer what you are talking about" (owner, 29 Nov, DreamWorks re-cut)
- Every film/studio named in the VO gets a `TOON` card at that word: the **film's title logo** (whole movie) or a **character cut-out + logo** combo (`X<name>_combo.png`), with the number beside it (green, red for losses).
- Logos: Wikimedia **Commons** text logos (`tools/last-hours/thumbs/cslogo.py` search, `csdl.py` download at 1400 px). Found ~40 of 45 DreamWorks/Pixar/Disney titles; El Dorado, Flushed Away, Bee Movie, Monsters vs Aliens had none (keep the photo).
- Sticker treatment: crop to letters, black logos -> white fill, 15 px dark outline; cut-outs/logos sit on a bright blurred **sky** (`render/toon_sky.jpg`) instead of a black blur.
- Remove any text overlay (list, typecenter, under) on the same moment as a TOON card: no text over text.
- Bug fixed: the TOON cache was keyed by image only, so a logo first shown full-width stayed full-width when reused with a number (overlap). Cache key = (image, has number).
- Text logos of films with women characters are fine (title text only); never their posters.
- Music: body beds now **12 dB** under the old level (owner: "make the music much lower"); hook keeps its level for ~20 s.
- UPDATE same day: owner prefers **full movie posters** over logos ("much better", "full image", not crops). Wikipedia posters are fair-use thumbnails (~380 px tall) and look blurry: use **IMP Awards** large posters (`tools/last-hours/thumbs/impget.sh`: `https://www.impawards.com/<year>/posters/<slug>[_verN]_xlg.jpg`, 1500 px). Several versions per film: pick the one **without women** (character posters of the male lead: Mr. Incredible, Megamind, Woody, Puss, Jack Frost, Mr. Wolf...). If the only good poster has a woman, paint her slot over with the poster's own background (Shrek cast poster: Fiona's slot). Films with no clean poster (Frozen, Little Mermaid, Beauty and the Beast, Madagascar, Sinbad) keep the title logo.

## 9. Faces must be in the picture (owner, 29 Nov — "a mistake you made a lot")
- Cover-fit Ken Burns keeps the photo centre, so on portraits the head falls off the top (Jerry Seinfeld cut at the chin).
- Fix for every render: `tools/last-hours/render/patch_faces.py <render>`. Before each KB move it detects the largest face (OpenCV Haar, cached). If the face is not fully inside the window, above the caption band, at both the start and end of the move, the move is re-aimed at the face (~42% from the top). Faces in the bottom 25% or at the far edges are ignored (false hits).
- Then list the changed shots and contact-sheet them (`render qa <times>`) before the full render. DreamWorks: 40 shots re-aimed (Katzenberg, Spielberg, Geffen, Allen, Lasseter, Seinfeld, Meledandri...).
- Environment: opencv-python-headless **4.10.0.84** in venv-chatterbox; never let it upgrade numpy (Chatterbox needs numpy<2).

## 10. Captions and number fonts (owner, 29 Nov)
- Old captions (condensed font on a grey box) "look like the CapCut default". Research: Montserrat is the most used caption font (Submagic, 2M videos), white with a thick black outline and soft shadow, no box.
- New: `tools/last-hours/render/patch_caps.py` style A = Montserrat ExtraBold 62, 7 px outline, blurred shadow, spoken word yellow, shrink to fit. Host-side captions Montserrat ExtraBold 70.
- Big numbers on TOON/COUNTER cards: Luckiest Guy (thumbnail font) with 10 px outline; the small line under: Montserrat ExtraBold 44.
- Show the owner 3 styles on real full-size frames (qa tiles are too small to judge text).

## 11. Channel review + Vice City fix (1 Dec 2026)
- 28 days: 3.8K views, 153 h, +13 subs (19), CTR 2.9%, avg view 3:55 (43%). Suggested 60%, Browse 33%, Search 3%. 98% new viewers.
- Vice City CTR 1.5% (2,054 impressions). Its first A/B test used 3 near-identical GTA-art thumbnails (text swap only): useless.
  RULE: every Test & Compare variant must be a DIFFERENT concept (different art/face/background), not a text swap.
  Test 2 live: A GTA poster (control) / B noir "VICE CITY WAS REAL." / C noir shocked Noah "621 MURDERS. ONE YEAR."
- Shorts work again (EgyptAir 83% viewed, Cyclops 95%): 3 teaser Shorts per long file stays the standard.
  Vice City teasers via teasers_more.py vice28 (captions now Montserrat ExtraBold via NEWCAPS), CTA voiced with cta_teasers.py,
  picked with pick_teasers.py (needs `uv run --with faster-whisper`; venv-chatterbox has no faster_whisper).
- render_vice28.py imports mshorts from 02_halloween/ (folder was emptied by a cleanup): restored from examples/the-last-hours/02_halloween/mshorts.py.
- Studio's own "Create Short" suggests clips too, but it crops the 16:9 frame; our vertical teasers are better.

## 12. First FUNNY-DOCUMENTARY file: #32 Prohibition (2 Dec 2026)
Owner: "videos like El Da7ee7, ~30 min, funny documentary, not the Last Hours doc style; write the script and make it with the new Noah style".
Analysis: docs/the-last-hours/research/DAHEEH_FORMAT_ANALYSIS_2026-12-02.md. Example files: examples/the-last-hours/32_prohibition/.
Script devices used (keep for every funny file):
- Cold-open SKETCH at a clock time ("Friday, Jan 16 1920, 11:59 PM, a bar in New York...") ending on a one-line spoiler.
- Fixed greeting: "Hey friends. I'm Noah, the File Keeper. And welcome to a new file."
- ONE everyday analogy for the whole topic in the first 2 min (office bans coffee -> Dave from IT sells espresso), then
  "That's X. No exaggeration." Call the analogy back in the lessons.
- Heckler lines ("Now somebody in the comments is typing: Noah, ...") on HOST cutaways (captions sit beside Noah).
- Running gags (Volstead's mustache, Dave from IT, "do your taxes"), US pop-culture comparisons (Amazon Prime, Starbucks, Fast & Furious).
- A "you and me" walk-through sketch mid-video (a night in a speakeasy, 1926).
- 4-reason recap, then a serious close with a one-line thesis ("You can ban a drink. You can't ban being thirsty."), then lessons as jokes.
- Noah used far more than the doc rule (~1 cutaway per 30-60 s) because the format is host-led; corner POPS on punchlines.
- Every joke sits on a VERIFIED fact; hedge disputed ones in the line itself ("legend says", "by some estimates", "he liked to say").
Production notes:
- Music: 1920s ragtime/jazz beds (Maple Leaf Rag, Frogs Legs Rag, Hyperfun, Sneaky Snitch, Hep Cats, Thinking Music; Kevin MacLeod CC BY),
  calm Eternity hook kept for the first ~45 s.
- COUNTER/TCARD/midask backgrounds cannot be mp4: extract `E##_zframe.png` for EVERY clip right after download.
- Portrait photos (Billy Sunday) crop the face in a 16:9 Ken Burns: use TOON(rid) (whole photo card) instead.
- C: drive FULL (0 GB) made Chatterbox segfault while loading (commit/pagefile). Fix: delete caches we created (the 1.4 GB
  faster-whisper-medium multilingual model), keep uv caches on E: (UV_CACHE_DIR=E:/AskHabibiAI/uv-cache). Check C: before VO.
- Commons rate-limits (429) heavy batches: images took ~1 h; run Pexels videos in a parallel script (separate tmp name).
- Thumbnails: Full Story look with REAL men cut out with rembg (u2net) and warm-toned, "THE FULL | PROHIBITION | STORY" wordmark.

### 12b. Owner notes on #32 v1 (2 Dec)
- Thumbnail: one face everybody knows, huge (Capone), US flag on US topics, fireball + Noah centred, a real photo prop, small stamp. No row of obscure faces, no cartoon ban icon.
- Music: louder than the 12 dB cut and chosen per scene (mob/noir jazz for Capone's rise). Film themes are never used.
- Voice: whole multi-sentence lines sound robotic: generate per 1-2 sentences, several takes, pick by pitch movement + pace.
- Thumbnail cut-outs: never paste a feathered photo box; merge two rembg masks (isnet = objects, u2net_human_seg = people), keep clear of Noah's hat, use the complete-hat pose (master); the shock drawings have a cropped brim.

## 12c. Prohibition v2 final (3 Dec 2026)
- Voice v2 (1-2 sentence chunks, best of 2-4 takes, approved "much better"); re-check every doubtful line against the script before rendering.
- Music: 29 scene-matched cues, 12 dB quiet offset removed; slow trumpet under "runs Chicago like a CEO".
- Check EVERY archive photo for a cut-off face or a mismatch with the words, not a sample.
- Render two segments at a time, then audio, then final. Verify duration, black/frozen parts, loudness, contact sheet.
- After any voice change: regenerate chapters and rebuild the music credits from the cue list.

## 12d. Genghis voice (4 Dec 2026)
- Respell foreign names for the voice only (vo_tts.txt from prep.py); captions keep vo_lines.txt spellings.
- 208 lines = ~7 h on CPU; retake doubtful lines with fix_takes + fix_pick (compare to vo_lines). Whisper with a name prompt can invent tails ("see you next time"): recheck unprompted before retaking.

### 12e. File #33 Genghis Khan (4 Dec 2026) - funny-doc build #2
- Same engine as #32: build_render_saddam.py gk33 + patch_gk33/toon/audio/faces/caps/numfonts, music offset 0 (rebuild.sh). ALWAYS rerun rebuild.sh after editing shots or cfg - a stale render_<key>.py crashed QA (VFILE None).
- Stock-clip audit on the QA sheet before rendering: drop anachronisms (Napoleonic re-enactors, cowboy riders, modern archers with flags) - use miniatures (Jami' al-tawarikh) or KB stills instead.
- Tall miniatures that don't crop well to 16:9: save a cropped copy as a new asset (B62 = lower half of B27) instead of fighting CROP fractions.
- Map labels must stay out of the caption band (moved SONG label up).
- Whisper with a name prompt invents tails ("see you next time"); confirm by RMS + unprompted pass, then cut in fix_words.py instead of re-recording.
- Final: 24:23, 20 chapters, 17 MacLeod tracks + Promises to Keep (CC BY). Not scheduled - owner decides.

### 12f. Owner feedback on #33 v1 (4 Dec) - PACING RULE
- "A lot of silence moments" after jokes: 0.38 s line gap + chunk tails + 0.9 s section gaps made punchlines land in dead air. Now standard: vo/tighten.py (line gap 0.12 s, section 0.30 s, inner pauses capped 0.14 s), word times remapped (no re-transcribe), engine GAPS threshold lowered to 0.1 s in rebuild.sh. Removed ~3 min of silence (24:17 -> 21:12).
- Music: Sneaky Adventure is BANNED ("really boring"). Replaced by Hyperfun, Investigations, Monkeys Spinning Monkeys, Marty Gots a Plan.
- Weak joke cut ("he did not leave a one-star review"): to cut a line without renumbering, keep it as a 0.02 s stub with no words and drop its shot/POP/sound hit.

### 12g. Uploads 5 Dec
- #32 Prohibition re-cut with tighten.py too (23:35 -> 20:43), scheduled Wed 30 Dec 22:00 (wuLplByb76E); #33 Genghis Sat 2 Jan 22:00 (Oz7s0CrAHsE). Cadence = Wed + Sat 22:00 Cairo.
- Big-file upload: file_upload takes ONE ~9.5 MB part per call (batch total also capped at 10.4 MB) -> split, feed each part to a hidden input, sort by name, new File(parts), DataTransfer onto ytcp-uploads-file-picker input. If the Create menu is hidden, click the 'Upload videos' paper-item via JS.
- After upload + schedule: delete local masters/build media (owner OK 5 Dec); YouTube is the archive.
