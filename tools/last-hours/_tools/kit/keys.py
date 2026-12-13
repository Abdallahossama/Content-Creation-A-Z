# keys.py: every (line, "word") cue in shots_*.py and cfg_*.py must be a word that is really spoken there; an unmatched cue silently fires 0.3 s into the line
import re, json, glob, sys
N = "D:/why habibi/_newchannel/"
for key, d, sh in (("bulger34", "34_whitey_bulger", "shots_bulger"), ("binladen35", "35_bin_laden_house", "shots_house"), ("fitz36", "36_edmund_fitzgerald", "shots_fitz")):
    if len(sys.argv) > 1 and key not in sys.argv[1:]: continue
    w = {x["line"]: [re.sub(r"[^a-z0-9]", "", y["w"].lower()) for y in x["words"]] for x in json.load(open(N + d + "/vo/vo_words.json", encoding="utf-8"))}
    for f in (N + d + f"/{sh}.py", N + f"_tools/cfg_{key}.py"):
        for n, L in enumerate(open(f, encoding="utf-8"), 1):
            if L.startswith("CAPFIX"): continue
            for i, q in re.findall(r'\((\d+), "([a-z0-9|:\'\-]+)"', L):
                if int(i) in w and not any(x.startswith(a) for x in w[int(i)] for a in q.split("|")): print(key, f.split("/")[-1], n, i, q, "::", " ".join(w[int(i)]))
