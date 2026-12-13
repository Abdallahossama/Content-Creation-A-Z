# 🚦 The gate: every new Last Hours video must pass (owner's order, 13 Dec 2026)

**No topic is researched past step 1, and no script is voiced or rendered, until the gate prints PASS.**
An exception needs the owner's explicit OK, written in the video's folder with the reason.

| Step | When | Command (from `tools/last-hours/`) |
|---|---|---|
| 1. 📊 Demand | before choosing | `uv run --no-project python topic_demand.py "search words"` |
| 2. 🎯 Topic gate | before the script | `uv run --no-project python gate.py topic <folder>/gate.json` |
| 3. ✍️ Script gate | before the voice | `uv run --no-project python gate.py script <folder>/gate.json <folder>/vo_lines.txt` |

Paste both results into the video's upload sheet. Template: `examples/the-last-hours/34_whitey_bulger/gate.json`.

## What it checks
- 🎯 **Topic:** famous name in the title · title 65 characters or less · one object · official file · 5+ related videos over 500K · a channel under 60K subs got 100K+ on it in the last year · a skipped angle · an honest unknown + two-sided question · no women needed on screen · enough free real images.
- ✍️ **Script:** 1,500-2,500 words · hook 200 words or less · no spoken ident · famous name and object in the hook · object returns 5+ times · no backstory block right after the hook · opens in the scene, not "Imagine" · no ask before 60% · legend against the file · ends on a question.

## ⚠️ How far to trust it
- Tested on 7 of our scripts. The **script gate does not separate winners from losers**: Saddam (923 views) and Gaddafi's court (34 views) have nearly the same script result. It removes known exit points. The **topic gate** is the one that matters for views.
- The 60K-subs, 500K and 60% limits are our working choices. "No Imagine" is still a test, not a proven rule. Recheck all of them after 5 gated videos.
- It is a command that has to be run; the render scripts do not block by themselves.
