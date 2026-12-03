"""After transcribe: cut whisper's invented tails, fix misheard caption words (only where the AUDIO is right)."""
import json, re, difflib
p = "vo_words.json"; d = json.load(open(p, encoding="utf-8"))
T = [l.strip() for l in open("vo_tts.txt", encoding="utf-8") if l.strip() and l.strip() != "##"]
n = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
NUM = re.compile(r"\d")
SUB = {"band's": "bans", "Bush.": "Busch.", "Bush": "Busch", "Filekeeper,": "File Keeper,", "Filekeeper": "File Keeper", "Elliott": "Eliot", "Philo": "fellow", "grand": "grain", "Falstead": "Volstead",
       "witch": "rich", "Rich": "Rich", "tummy": "Tommy", "11.59": "11:59", "Cassidy": "Cassiday", "brown": "round", "Brown": "Round"}
log = []
for sg in d:
    i = sg["line"]; tw = [n(w) for w in T[i].split()]; hw = [n(w["w"]) for w in sg["words"]]
    sm = difflib.SequenceMatcher(None, tw, hw, autojunk=False); blocks = [b for b in sm.get_matching_blocks() if b.size]
    if blocks:
        b = blocks[-1]; tl, hl = b.a + b.size, b.b + b.size                     # last matched word
        extra = len(hw) - hl; missing = len(tw) - tl
        if extra > missing + 2 or (missing == 0 and extra > 0):
            cut = [w["w"] for w in sg["words"][hl + missing:]]; sg["words"] = sg["words"][:hl + missing]; log.append((i, "cut", "".join(cut)))
    for w in sg["words"]:
        s = w["w"].strip()
        if s in SUB and SUB[s] != s and n(SUB[s]) and any(n(x) in tw for x in SUB[s].split()): w["w"] = w["w"].replace(s, SUB[s]); log.append((i, s, SUB[s]))
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False)
for l in log: print(l)
