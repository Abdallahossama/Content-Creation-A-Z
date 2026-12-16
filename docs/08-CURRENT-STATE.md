# Current state (30 Oct 2026): update this file whenever the schedule changes

## The Last Hours: long files (22:00 Cairo; Studio field = Cairo time since 29 Oct)
| Date | File | Video ID | Notes |
|---|---|---|---|
| live | Alcatraz | 16b37-3-Z-Q | title A/B running |
| live | Roanoke | EKnsZ8kI_1Q | |
| live | Franklin | bUkhghG5Hs0 | title A/B: old vs "The Franklin Expedition: …" |
| live | D.B. Cooper | 1rWdT-lGkBI | end screen 31 Oct: playlist box → Alcatraz video (end-screen CTR was 0 % vs Franklin 4 %); now Subscribe + Franklin + Alcatraz |
| **Sat 31 Oct 22:00** | **18 The Muslim Brotherhood / Banna's last hours** | 1CzBdYMw9T8 | SCHEDULED 31 Oct ~19:20; title+thumb A/B (I / I4 / I5, titles without El-Sayed); new playlist "Files: People" (created 31 Oct); end screen Cooper + Subscribe + Alcatraz (imported from Cooper); English captions PUBLISHED (after processing; publishing during upload fails, save as draft first); pin + heart at 22:00 |
| **Sun 1 Nov** | Saddam / al-Khuld Hall | 79Wix9PwPpY | MOVED from Mon 2 Nov (owner 31 Oct: 2 a week; today MB, tomorrow Saddam); owner keeps current A/B; Studio date changed 31 Oct ✅ |
| Sun 8 Nov | Andrée balloon | vyX1mYdiWGw | pair 2 title = "Andrée's Balloon: …" |
| Mon 9 Nov | Gaddafi / Benghazi stadium | kJYD15hkP48 | |
| Sun 15 Nov | Flight 19 | r0wpGQzHVJ8 | |
| Mon 16 Nov | USS Cyclops | eyc6dLMqf-U | |
| Sun 22 Nov | EgyptAir 990 | AIbcwBZsxdY | title A/B (old vs "EgyptAir 990: …") |
| **Mon 23 Nov** | Flannan Isles | Rz0qyy9-7GE | MOVED from Sun 1 Nov (owner 31 Oct; Studio date changed 31 Oct ✅); title+thumb A/B (new name title + E2); its end card still says "next: Saddam" (already out by then: fine) |
| Sun 29 Nov | **Göring's last night** (file 13) | XJYc9KLbzJ0 | scheduled 29 Oct; title+thumb A/B (mix: 1 B&W + 2 colour); English captions saved as draft, publish after processing |
| Mon 30 Nov | **Battle of Alcatraz 1946** (file 14) | MiC9JTGkWq8 | File Keeper render; title+thumb A/B (A_KEY_107 B&W + 2 colour); teasers SCHEDULED 19:00: T1 KpQ1WWaIXLg Tue 1 Dec, T2 sjP79gckYY4 Thu 3 Dec, T3 KunZPPLxYlU Sat 5 Dec (Related video → MiC9JTGkWq8 after 30 Nov 22:00) |

All 9 above = the **File Keeper re-uploads of 30 Oct** (old ids Private as "OLD COPY (delete)" for the owner; table in
`_upload_queue_last_hours/branded/REUPLOAD_PLAN.txt`). When each goes public: Shorts related links + pinned comment → new id.

## Shorts gap 23-29 Nov: FILLED 30 Oct (19:00 Cairo, teasers_more.py)
EgyptAir AdZ95n42xwI 23 · _w492FOuMUU 25 · rTYz0T8oPtk 27 (related → AIbcwBZsxdY after 22 Nov) · Cyclops ccw9IAFC6fI 24 ·
rglfPKhCUpM 26 · L0YS7Y3U2Gg 28 · vC0fLGBtvxU 29 (related → eyc6dLMqf-U after 16 Nov). Teaser tool: per-file `wfix` table for
whisper's clock times ("149 | and | 45." → "1:49:45.").

## Ask Habibi: STOPPED (30 Oct 2026)
Owner: content only for The Last Hours. Ask Habibi-only folders moved to `D:\why habibi\_ASK_HABIBI_ARCHIVE (delete me)` (1.6 GB) next to the
older `E:\why habibi OLD ask habibi (delete me)` (36 GB); the owner deletes both. Shared tools stay (see docs/06 header).

## Next long files (in production since 30 Oct: owner "yes download both and go ahead", then "go Gaddafi")
| Slot | File | State |
|---|---|---|
| Sun 6 Dec 22:00 | 15 USS Indianapolis 1945 | teasers SCHEDULED 19:00: T2 3uDYFTYLZbw Mon 7 Dec, T1 3AcWe5o06ls Wed 9, T3 651VcEizRvM Fri 11, T4 Cbl_VEaMIKU Sun 13; **YXgJ09aCfXw SCHEDULED 6 Nov** (A/B title+thumb A/B/C COLOR + 3 titles, Files: Escapes and Disappearances, end screen Subscribe + Cyclops eyc6dLMqf-U + Cole & Roe qxCLouHiLjE, captions draft -> publish after processing); 35/35 downloaded; script 91 lines (~11 min, hook 86); VO done, 4 lines re-voiced; render_indy.py (from render_alcatraz46 + shots_indy.py); 3 A/B thumbs drafted (8 PLANES / HE TESTIFIED / HE LOOKED DOWN); 4 teasers planned |
| Mon 7 Dec 22:00 | 16 Cole & Roe, Alcatraz 1937 | teasers SCHEDULED 19:00: T2 x23BFO50yLY Tue 8 Dec, T3 SI5hP4pC7C4 Thu 10 Dec, T4 6AU17rfV-04 Sat 12 Dec T1 -0Md-VcmQMQ Mon 14 Dec; **qxCLouHiLjE SCHEDULED 6 Nov** (A/B title+thumb A/B/C COLOR + 3 titles, Files: Escapes and Disappearances, end screen Subscribe + 1962 FBI 16b37-3-Z-Q + Alcatraz 1946 MiC9JTGkWq8, captions draft replaced the auto ones -> publish after processing); 28/28 downloaded (Utah PDFs via the browser's Download button: curl gets 418); pages cropped to the articles; script 70 lines (~8.5 min, hook 77); render_coleroe.py; thumbs drafted (WHERE DID THEY GO? / DROWNED? OR FREE? / NEVER FOUND) |
| **Sun 13 Dec 22:00** | 17 Gaddafi's last day (20 Oct 2011, Sirte) | **9kB8VIKkhJQ SCHEDULED 31 Oct** (A/B E/D/B + 3 titles, Files: People, end screen Benghazi kJYD15hkP48 + Subscribe + Alcatraz, captions draft -> publish after processing); owner 31 Oct "ok 13 Dec"; RE-RENDERED 31 Oct with the face/zoom fixes (lesson 54), in _upload_queue_last_hours/FILE17_GADDAFI_slot_tbd; thumbs E/D/B + titles APPROVED; 60 assets in (13 real CC BY/PD clips, all checked: men only); script 61 lines (~8 min; hook "king of kings of Africa"; Clinton "captured or killed soon" as narration); thumbs E (ONE AFRICA. ONE KING.) + D + B proposed; VO next (Chatterbox alone) |
| after the 3 Nov vote | 18 The Muslim Brotherhood: Banna's last hours (Sat 12 Feb 1949, Cairo) | owner "go ahead" 31 Oct. Story-first "who are they" doc, no terrorist/politics debate; 1948 events (jeep case, PM Nuqrashi shot) told straight as plot twists. Owner wants Abdul El-Sayed (Michigan Senate nominee) in it for reach: factual only (hook line + ~45 s last chapter: Jan 2026 US labels on 3 branches, the Rogers/Trump claims, the 2012 letter, his denial, fact-checks; no opinion). Thumbs: A Banna + logo + MUSLIM BROTHERHOOD; B El-Sayed + ACCUSED stamp only with a PD photo. Refused: Banna + logo + El-Sayed in one row (reads founder to member). Reference: Abdullah Elshrif ep 30 (structure only). Research agent running |
Thumbnails go to the owner before upload. People-file ideas for later: Dillinger 1934, the Bin Laden raid 2011, Che 1967.

## Shorts (daily 19:00 Cairo)
27 Oct → 22 Nov scheduled: standalone mystery Shorts (Alcatraz CTA), Cooper ×3 on 2-4 Nov, Wow/Somerton/Tunguska 5-7 Nov,
Saddam/Andrée/Gaddafi/Flight 19/Franklin teasers to 22 Nov. Re-cut 29 Oct: Cooper Short NxwUdovTFrw (31 Oct) and Flannan Short
Lr0iaGmD4kE (1 Nov) end on their own long files (old copies Private).

## Open tasks
- THUMBNAIL PLAN (owner, 30 Oct): a dedicated plan later; click-through (2.6-2.8 %) is the bottleneck, retention is fine.
- FILE KEEPER RE-BRAND (30 Oct): 8 scheduled long files patched (_cta/brand_patch.py) and re-uploaded on the same dates; Alcatraz 1946 branded in its render.
- Related-video links (picker lists PUBLIC videos only; NxwUdovTFrw → 1rWdT-lGkBI done 30 Oct): Lr0iaGmD4kE (Flannan Short, MOVED 31 Oct to Tue 24 Nov 23:00 Cairo: 19:00 that day is a Cyclops Short) → Rz0qyy9-7GE after 23 Nov 22:00;
  Saddam teasers → 79Wix9PwPpY after 1 Nov 22:00; Gaddafi → _A_Ae9ddTSI after 9 Nov; Andrée → D6AbVT_ODoM after 8 Nov; Flight 19 → Sd9q1pKG4LM after 15 Nov.
- Pin + heart each new video's comment on its day (texts in `docs/the-last-hours/PINNED_COMMENTS.txt` and each teaser sheet).
- Göring (-5GSUfE4PEY): English captions published 30 Oct; pin + heart on 29 Nov.
  3 teaser Shorts SCHEDULED 30 Oct (19:00 Cairo): T1 xoFhkNH8cN0 Mon 30 Nov, T2 Pi5wwPxSBS4 Wed 2 Dec, T3 -430uUw_W7s Fri 4 Dec.
  After 29 Nov 22:00: related video -> -5GSUfE4PEY on all 3 (the picker lists public videos only); pin + heart each on its day.
- Shorts gap: nothing scheduled 23-29 Nov.
- Check Franklin/Cooper impressions after the title tests; ideas kept: Battle of Alcatraz 1946, Cole & Roe 1937, Oswald's last 48 hours.
- 31 Oct 22:03: File 18 Muslim Brotherhood (1CzBdYMw9T8) PUBLIC; prepared comment posted as @TheLastHoursDocs, pinned + hearted.

## December 2026 slate (owner 6 Nov: "ok swap escobar for washington, go ahead")
| Slot (22:00 Cairo) | File | Folder | State |
|---|---|---|---|
| Mon 14 Dec | 19 Glenn Miller vanishes, 15 Dec 1944 | 19_glenn_miller | research agent running (research.md + assets.md) |
| Sun 20 Dec | 20 Ceausescu's last days, 21-25 Dec 1989 | 20_ceausescu_last_days | research agent running |
| Mon 21 Dec | 21 Pan Am 103 / Lockerbie, 21 Dec 1988 | 21_pan_am_103 | research agent running; accused's US trial Jan 2027: "accused/alleged" only |
| Sun 27 Dec | 22 Washington crosses the Delaware -> Trenton, 25-26 Dec 1776 (250th) | 22_washington_trenton | research agent running (replaces Escobar) |
| Mon 28 Dec | 23 Rasputin's last night, 29-30 Dec 1916 | 23_rasputin_last_night | research agent running |
Next: owner OKs the download lists -> scripts -> voice -> renders -> thumbnails (owner) -> uploads. Research summary: docs/the-last-hours/research/DECEMBER_2026_TOPICS.md

## 11 Nov 2026: File 25 Mallory & Irvine (Everest 1924) RENDERED, not uploaded
- Owner asked to copy the editing style of a Mudawanat explainer (youtu.be/qAp0-wVxg3E): light grid paper, red/yellow word labels,
  cream chapter cards with a de-blurring title, archive photos with slow push-ins, 1920x1080/30. Own script, own voice clone, no copying of
  that video's script/title/thumbnail.
- First topic (Patient Zero / HIV origin) was dropped: the renderer and shot list got stopped by a safety check 3 times. Files kept in
  `_newchannel/24_patient_zero/` (script, 30 images, English VO 9:06), unused.
- `_newchannel/25_mallory_irvine/export/TheLastHours_25_Mallory_Irvine.mp4` (7:16) + thumbs A DID THEY MAKE IT? / B LAST SEEN 12:50 PM /
  C THE CAMERA IS STILL UP THERE + UPLOAD_COPY_PASTE.txt (3 titles, chapters, sources, credits, tags, pinned comment).
- Engine: `pz_base.py / pz_draw.py / pz_scenes.py / pz_map.py / pz_main.py` + `mi_shots.py` (shot list) + `thumbs_mi.py`; kit `_arabic_docs/_tools/akit.py`.
- Lessons: check every group photo's caption (the 1924 "European members" photo was taken AFTER Mallory/Irvine died); verify every
  download opens before a render (a Wikimedia error page cost one segment); cast numpy floats to float before PIL filters.
- UPLOADED 12 Nov: **6RvE-avL4NI**, SCHEDULED Thu 12 Nov 2026 22:00 Cairo (owner: "schedule soonest"). A/B title+thumb A/B/C, Files: Escapes and Disappearances, captions DRAFT, end screen from qxCLouHiLjE.
- Upload trick for files > 10 MB (owner upload never showed up): split into 9.5 MB parts, load each into a hidden file input made in the Studio page, join as one File in JS and set it on the uploader input (DataTransfer). Captions file: patch HTMLInputElement.click once to fill the picker.

## Schedule reorder, 14 Nov 2026 (owner OK: "Yes, reorder")
All long videos go out at 22:00 Cairo.

| Date | Video | Studio ID | Note |
|---|---|---|---|
| Sun 15 Nov | **Gaddafi last day** | 9kB8VIKkhJQ | famous name first; was 13 Dec |
| Mon 16 Nov | Flight 19 | r0wpGQzHVJ8 | |
| Sun 22 Nov | Cyclops | eyc6dLMqf-U | |
| Mon 23 Nov | EgyptAir | AIbcwBZsxdY | |
| Sun 29 Nov | Göring | | unchanged |
| Mon 30 Nov | Alcatraz 1946 | | unchanged |
| Sun 6 Dec | Indianapolis | | unchanged |
| Mon 7 Dec | Cole & Roe | | unchanged |
| Sun 13 Dec | Flannan | Rz0qyy9-7GE | was 23 Nov |

Two Shorts moved:
- The EgyptAir teaser AdZ95n42xwI moved to 24 Nov 23:00, so it lands after its long video.
- The Flannan teaser Lr0iaGmD4kE moved to 15 Dec 23:00.

**Rule for future reorders:**
- Keep the burned-in NEXT FILE chains in order:
  - Flight 19 -> Cyclops -> EgyptAir -> Göring -> Alcatraz 46
  - Indianapolis -> Cole & Roe
- A teaser Short never goes out before its long video.
- 14 Nov: Gaddafi last day (9kB8VIKkhJQ) English captions published (were a draft).
- 14 Nov: Cole & Roe (qxCLouHiLjE) and Indianapolis (YXgJ09aCfXw) captions published too; Studio Languages > Drafts tab is empty (check THAT tab, not All).

## 13 Dec 2026: files 34, 35, 36 finished (NOT uploaded, no dates yet)
| File | Master (F:/LastHours_exports) | Length | Thumbnail (owner OK) |
|---|---|---|---|
| 34 Whitey Bulger | TheLastHours_34_Whitey_Bulger.mp4 | 9:22 | B "survived 12 hours" |
| 35 The house in Abbottabad | TheLastHours_35_Bin_Laden_House.mp4 | 8:43 | C "four meters" |
| 36 The Edmund Fitzgerald | TheLastHours_36_Edmund_Fitzgerald.mp4 | 8:55 | A "ten minutes" |

All three passed gate.py (topic + script). Upload sheets and captions: each episode's `export/` folder. Thumbnails approved 13 Dec. The owner still has to confirm dates (proposed: Sat 9, Sun 10, Sat 16 Jan 22:00) and upload the files.
Build tool = `tools/last-hours/_tools/kit` (build.sh, keys.py, render.sh, sheets.py).

## 13 Dec 2026, 23:25 Cairo: first numbers
- Cartoon Network (282IEfMFzYw): 4 impressions, 0 views after 1 h 25. Genghis (Oz7s0CrAHsE): 7 impressions, 4 views (all direct) after 25 h. Not a click problem: YouTube has hardly shown them. Re-check 14 Dec.
- Göring Short took off; proposed to the owner: release the long Göring file (XJYc9KLbzJ0, now 20 Dec) early. Awaiting OK. Göring Shorts 2 and 3 are set for 14 and 15 Dec.
- 13 Dec, 23:40 Cairo (owner OK): the long Göring file XJYc9KLbzJ0 is PUBLIC (was 20 Dec). Related video set to it on all 3 Göring Shorts (xoFhkNH8cN0 live, Pi5wwPxSBS4 14 Dec, -430uUw_W7s 15 Dec). Comments posted, pinned and hearted as @TheLastHoursDocs on the long, Short 1 and Cartoon Network. Sun 20 Dec is now a free slot (Bulger proposed, not confirmed).
- AI label: Pixar, DreamWorks, Cartoon Network and Genghis show "AI" under the title because our upload sheets set "AI use" to Yes. YouTube Help (answer/14328491) lists cloning your own voice for voice-over as NOT needing disclosure; it requires it for real people made to say/do things, altered footage of real events, and realistic invented scenes. Files 29, 30, 31 and 33 have no such scenes on record; Pixar got 1,431 impressions in 18 h with the label. Owner OK 13 Dec: set to No on files 29, 30, 31, 33 (public) and 32 (scheduled 19 Dec). YouTube says the label alone does not limit audience.

### 15 Dec 2026
- Owner OK: Saddam capture (File 26) goes out Sat 19 Dec 22:00. Prohibition moved to Sat 9 Jan 22:00 (saved in Studio). Thumbnail B2_FIRST_WORDS approved 15 Dec (no A/B test).
- Why: channel impressions fell 81%. See docs/the-last-hours/DIAGNOSIS_2026-12-15.md.
- Finished long videos NOT in Studio on 15 Dec (checked against the full Studio list): 26, 27, 34, 35, 36. All five sit in F:/LastHours_exports/UPLOAD_NOW for the owner to drag in as drafts. Also finished, not posted: DeepDive_Alcatraz_Ep1 (vertical, 2:46).
- OWNER OK 15 Dec (dates + File 27 thumbnail B2_PHONES_RANG): 20 Dec Bin Laden, 27 Dec Saddam last day, 2 Jan Bulger, 10 Jan Alcatraz 1946 (from 27 Dec), 16 Jan Flannan (from 2 Jan), 17 Jan Fitzgerald. Unchanged: 26 Dec Indianapolis, 3 Jan Cole & Roe, 9 Jan Prohibition.
- DONE 15 Dec in Studio: Alcatraz 1946 (MiC9JTGkWq8) -> Sun 10 Jan 22:00; Flannan (Rz0qyy9-7GE) -> Sat 16 Jan 22:00. Shorts 19:00: KpQ1WWaIXLg 11 Jan, sjP79gckYY4 12 Jan, KunZPPLxYlU 13 Jan (Alcatraz 1946), Lr0iaGmD4kE 17 Jan (Flannan).
- SCHEDULED 15 Dec, all 22:00 Cairo, details filled from each sheet: 26 Saddam capture WGZD5kenB_A Sat 19 Dec; 35 Bin Laden house omWoepZfTNQ Sun 20 Dec; 27 Saddam last day QB5yBjfaYh4 Sun 27 Dec; 34 Bulger mxGubIaXfYY Sat 2 Jan; 36 Fitzgerald TsvJTrgaIME Sun 17 Jan (playlist Files: Unexplained). All five 100% uploaded. End screens on all five (36 links Cyclops eyc6dLMqf-U because Indianapolis is not public yet). Captions published on all five. Goering Short 2 (Pi5wwPxSBS4) comment pinned + hearted 15 Dec. Goering Short 3 (-430uUw_W7s) went live 15 Dec 20:00; comment pinned + hearted; related video set on Shorts 2 and 3.

### 16 Dec 2026
- OWNER RULE: **one long video per week.** Slot: Saturday 22:00 Cairo (day picked by Claude). This replaces Sat + Sun and every date in the 15 Dec section.
- Long videos, saved in Studio 16 Dec: 19 Dec Saddam capture WGZD5kenB_A; 26 Dec Saddam last day QB5yBjfaYh4 (kept just before the 20th anniversary, 30 Dec); 2 Jan Indianapolis YXgJ09aCfXw; 9 Jan Bin Laden house omWoepZfTNQ; 16 Jan Bulger mxGubIaXfYY; 23 Jan Cole & Roe qxCLouHiLjE; 30 Jan Prohibition wuLplByb76E; 6 Feb Alcatraz 1946 MiC9JTGkWq8; 13 Feb Flannan Rz0qyy9-7GE; 20 Feb Fitzgerald TsvJTrgaIME. Next free slot: 27 Feb.
- OWNER OK: Shorts start the day AFTER their long video. Indianapolis 3-6 Jan (3uDYFTYLZbw, 3AcWe5o06ls, 651VcEizRvM, Cbl_VEaMIKU); Cole & Roe 24-27 Jan (x23BFO50yLY, SI5hP4pC7C4, 6AU17rfV-04, -0Md-VcmQMQ); Alcatraz 1946 7-9 Feb (KpQ1WWaIXLg, sjP79gckYY4, KunZPPLxYlU); Flannan 14 Feb (Lr0iaGmD4kE, set to 23:00).
- TO DO: all 12 of these Shorts have Related video = None. Set it once each long video is public, before its first Short goes live.
- Studio date recipe: /video/ID/edit, open Visibility, click the date, Ctrl+A, type "9 Jan 2027", Enter, Done, Save, wait for "Changes saved". The time stays as it was.
- Cleanup 16 Dec (owner OK): 18.5 GB deleted from D:/why habibi (render pieces, duplicate masters, old VO takes, local copies of published videos). Masters of 26, 27, 34, 35, 36 exist only in F:/LastHours_exports/UPLOAD_NOW; offer to delete each once it is public. Flannan master stays in _upload_queue_last_hours/branded.
