"""THE GATE: no Last Hours video is voiced or rendered until this prints PASS.

  uv run --no-project python gate.py topic  <folder>/gate.json
  uv run --no-project python gate.py script <folder>/gate.json <folder>/vo_lines.txt

Why each rule exists: docs/the-last-hours/DEEP_ANALYSIS_2026-12-13.md
gate.json: {"title","name","object","object_words":[..],"official_file","neighbours_500k":int,
  "small_channel_hit":{"title","views","channel","subs","url"},"new_angle","unknown","question",
  "no_women_ok":bool,"images_ok":bool}
"""
import json, re, sys

def topic(g):
    t = g.get("title", ""); last = g.get("name", "?").split()[-1]
    h = g.get("small_channel_hit") or {}
    return [
        ("famous name is in the title", last.lower() in t.lower()),
        ("title is 65 characters or less", 0 < len(t) <= 65),
        ("one object carries the film", bool(g.get("object"))),
        ("an official file / transcript / report is named", bool(g.get("official_file"))),
        ("5+ related videos with 500K+ views", g.get("neighbours_500k", 0) >= 5),
        ("a channel under 60K subs got 100K+ on it in the last year", h.get("views", 0) >= 100_000 and 0 < h.get("subs", 0) < 60_000),
        ("an angle the big videos skip", bool(g.get("new_angle"))),
        ("what nobody knows + a two-sided question", bool(g.get("unknown")) and bool(g.get("question"))),
        ("can be shown with no women on screen", g.get("no_women_ok") is True),
        ("enough free real images", g.get("images_ok") is True),
    ]

def script(g, path):
    raw = [l.strip() for l in open(path, encoding="utf-8") if l.strip()]
    secs, cur = [], []
    for l in raw:
        if l.startswith("##"): secs.append(cur); cur = []
        else: cur.append(l)
    secs = [s for s in secs + [cur] if s]
    body = [l for s in secs for l in s]; full = " ".join(body); words = len(full.split())
    hook = " ".join(secs[0]); after = " ".join(secs[1][:3]) if len(secs) > 1 else ""
    ow = "|".join(map(re.escape, g.get("object_words") or [g.get("object", "~none~")]))
    hits = lambda s: len(re.findall(ow, s, re.I))
    back = r"(years?|months?) (earlier|before)|was born in|go back"
    ask = [i for i, l in enumerate(body) if re.search(r"\bsubscribe", l, re.I)]
    pos = [sum(len(x.split()) for x in body[:i]) / words for i in ask]
    return [
        ("length 1,500-2,500 words (about 10-15 min)", 1500 <= words <= 2500, words),
        ("hook is 200 words or less (winners: 110-197)", len(hook.split()) <= 200, len(hook.split())),
        ("no spoken channel ident", not re.search(r"this is the last hours|welcome (back )?to", full, re.I), ""),
        ("famous name in the hook", g["name"].split()[-1].lower() in hook.lower(), ""),
        ("the object is in the hook", hits(hook) >= 1, hits(hook)),
        ("the object returns 5+ times", hits(full) >= 5, hits(full)),
        ("no backstory block right after the hook", not re.search(back, after, re.I), ""),
        ("opens in the scene, not with 'Imagine'", not re.match(r"imagine", body[0], re.I), ""),
        ("no ask before 60% of the film", not [p for p in pos if p < .6], [round(p, 2) for p in pos]),
        ("legend against the file", bool(re.search(r"myth|legend|record (doesn't|never)|never says|some say|nobody knows|no (recording|transcript)", full, re.I)), ""),
        ("ends on a question", any("?" in l for l in body[-4:]), ""),
    ]

if __name__ == "__main__":
    g = json.load(open(sys.argv[2], encoding="utf-8"))
    res = topic(g) if sys.argv[1] == "topic" else script(g, sys.argv[3])
    for r in res: print("OK  " if r[1] else "FAIL", r[0], *[f"[{x}]" for x in r[2:] if x != ""])
    bad = sum(not r[1] for r in res)
    print("PASS" if not bad else f"BLOCKED: fix {bad} item(s)"); sys.exit(bool(bad))
