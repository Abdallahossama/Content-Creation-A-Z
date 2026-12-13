# Owner rules (hard rules first; each one came from real feedback, see `docs/memory/` for the dated source)

## Never
| Rule | Why / source |
|---|---|
| **No women or girls in ANY visual**: photos, paintings, figurines, thumbnails, crowds (crop them out or skip the image). Women may be named in narration only. | Owner hard rule (`memory/no-women-in-visuals.md`) |
| **No AI images, no cartoons as stand-ins.** Real photos, documents, film, maps; stand-in textures are labelled "ILLUSTRATIVE". No AI colourisation. | `real-not-cartoon.md`, `no-ai-slop-design.md` |
| **Copyright-safe only.** US government works (NARA, Army, FBI, NASA), public-domain newsreels, Pexels, Wikimedia PD/CC (credit), incompetech music (CC BY), our own SFX. Never film/TV stills, AP/Getty/Alamy, imgflip memes, commercial music. A `CREDITS.md` per video. | `copyright-safe-only.md` |
| **No graphic content.** Never show executions, gallows in use, dead bodies. One plain line for deaths. No glorifying words (genius, legend, outsmarted). Nazi-era: no swastika-heavy frames and never in thumbnails. | YouTube advertiser rules (research.md §13 in the Göring file) |
| **Never permanently delete** (videos, comments, files). Archive, move, or set Private ("OLD COPY"). Ask the owner to delete their own duplicates. | Standing instruction |
| **Never type passwords/credentials, create accounts, or solve CAPTCHAs.** | Safety |
| **Don't toggle the "altered content / AI" disclosure**; the owner does it. | Owner: "I will do it later by myself" Upload sheets must not say Yes for the owner's own voice clone or the illustrated host alone: YouTube does not require it. Realistic AI scenes DO need Yes. |
| **No text over text** on screen: one text per screen slot; the next replaces the previous. | `edit-notes-last-hours.md` |
| **No 8-bit voice joins** (ffmpeg anullsrc concat); decode to float, insert numpy zeros. | `clean-voice-mix.md` |

## Ask first (and only these)
1. **Downloads:** list file, source, size, licence; wait for OK (a download list in `research/assets.md`).
2. **Thumbnails:** show new or replacement thumbnails (a contact sheet) and wait for OK before uploading or touching an A/B test.
3. **Anything published, sent or deleted that was not asked for.** Posting the prepared pinned comments is pre-approved (rule below).
Everything else: just do it and report the result. The owner wants finished results, not approval loops.

## Always
| Rule | Detail |
|---|---|
| **Pin + heart** the prepared comment on every new long video and Short the moment it goes public. | Switch Studio/YouTube to **The Last Hours** first (it often falls back to the owner's personal channel); the watch page must show "Analytics / Edit video", not "Subscribe". |
| **Every Short sends viewers to its long video by name:** end card "THE FULL FILE" + spoken line naming it + related-video link + pinned comment with the exact title and "(tap the link above the title)". | 26 Oct |
| **Schedule:** long videos Sun + Mon 22:00 Cairo (never Saturday); Shorts daily 19:00 Cairo. | Studio's "Local Time" field follows the PC clock (GMT+2 since 29 Oct 2026): type the Cairo time itself; zoom on the zone chip first. |
| **The ask:** one silent "SUBSCRIBE FOR THE NEXT FILE" badge at 60-80% after a payoff; one spoken ask at the very end. From 29 Oct the end ask is warm and polite: "This channel is brand new, and every file takes weeks to rebuild from the real records. If this one was worth your time, a like and a subscribe would mean a lot. They really help a small channel get seen. And tell me in the comments: whose last hours should I open next? I read every one." | `last-hours-subscribe-asks.md` |
| **Hook:** frame 1 = hero image + text already on screen + hit SFX; line 1-2 "Imagine…" or a shocking count (exact facts, hookscore ≥ 70); line 3 weekday + date + clock; promise the payoff by 0:30. No spoken channel ident, no backstory block. | `last-hours-hook-style.md`, LESSONS |
| **Facts:** every number/quote from research.md "safe lines"; run the do-not-say list against VO, cards, titles, descriptions, pinned comments, Shorts. Primary documents beat press reports. | LESSONS 11 |
| **Thumbnails:** one real hero image filling the frame, big subject, 1-3 words on a red/black block, the **date big** (yellow/red block), channel colour look (teal shadows, warm highlights). Never flat colour backgrounds, never collages of faint ghosted faces. | `last-hours-thumbnail-style.md` |
| **Music:** incompetech only, ~19-22 dB under the voice (louder in the cold open: about -11 dB), master -14 to -16 LUFS. | `clean-voice-mix.md` |
| **Each export folder gets `UPLOAD_COPY_PASTE.txt`** (title, description, tags, settings, end screen, pinned comment, schedule). | `upload-copy-paste-sheet.md` |
| **Short replies, tables.** The owner skims. | — |

## Brand and calls to action (30 Oct 2026)
- The Last Hours host persona is **The File Keeper** (drawn detective mark, no AI). Every long file carries it: 1.5 s mark stamp, silent
  75 % badge naming the next file, end sign-off naming the next file. No spoken ident, no pause for branding. Spec: docs/09.
- Already-scheduled files get re-branded and re-uploaded; old copies go Private for the owner to delete (never delete yourself).
- The repo/skill is updated by default with every such decision, without asking (owner's standing order).
- **Colour (owner, 30 Oct):** the noir brand never recolours the video. B&W sources stay B&W; colour photos/footage keep their colour,
  slightly muted; EVERY frame gets the same film finish (the renderers' `grade_im` + `film()`: print curve, ~0.86 saturation, grain).

## Edit rules added 28-29 Nov 2026 (see 15-FULL-STORY-EDIT-STANDARD.md)
- **Faces in frame:** a photo of a person must show the face; run the face guard on every render ("a mistake you made a lot").
- **Show what we talk about:** full, sharp posters for every film mentioned; no women on posters (pick another version / paint out / logo).
- **Captions:** Montserrat ExtraBold + outline + shadow, yellow spoken word, no box. Numbers in Luckiest Guy.
- **Audio:** no robotic "exciter" on the voice; calm short hook music; music low (beds -12 dB).

## 🚦 13 Dec 2026: the gate (owner order)
Every new Last Hours video must PASS `docs/the-last-hours/NEXT_VIDEO_GATE.md` before script and before voice. Exceptions only with the owner's explicit OK.
