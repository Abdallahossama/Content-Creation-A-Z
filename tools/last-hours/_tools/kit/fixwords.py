"""fixwords.py <key>   put the script's own words on the heard timings (vo_words.json), so captions never show a mishearing.
Numbers stay as digits; clock times become 6:19. Keeps vo_words_raw.json. Run after hear.py, before build.sh."""
import sys, json, difflib, os, shutil; from K import *
R = root(sys.argv[1]); P = R + "vo/vo_words.json"; RAW = R + "vo/vo_words_raw.json"
if not os.path.exists(RAW): shutil.copy(P, RAW)
J = json.load(open(RAW, encoding="utf-8")); S = [x for x, _ in lines(R + "vo_lines.txt")]
U = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); T = dict(twenty=20, thirty=30, forty=40, fifty=50)
def n(w):
    if w in U: return U.index(w)
    a = w.split("-"); return T[a[0]] + (U.index(a[1]) if len(a) > 1 and a[1] in U else 0) if a[0] in T else None
def clock(ws):
    v = [n(w) if w != "oh" else 0 for w in ws]
    if len(v) == 3 and ws[1] == "oh": v = [v[0], v[2]]
    return f"{v[0]}:{v[1]:02d}" if len(v) == 2 and None not in v and 1 <= v[0] <= 12 and v[1] < 60 and (v[1] >= 10 or "oh" in ws) else None
def k(w): return re.sub(r"[^a-z0-9-]", "", w.lower())
for L in J:
    H = []                                              # heard words, split tokens (" 6" ".19") joined
    for w in L["words"]:
        if H and not w["w"].startswith(" "): H[-1]["w"] += w["w"]; H[-1]["e"] = w["e"]
        else: H.append(dict(w))
    sw = S[L["line"]].split(); out = []
    for op, a, b, c, d in difflib.SequenceMatcher(None, [k(x["w"]) for x in H], [k(x) for x in sw], autojunk=False).get_opcodes():
        h, s = H[a:b], sw[c:d]
        if op == "equal": out += [{**x, "w": " " + t} for x, t in zip(h, s)]; continue
        if not h: print(L["line"], "not heard:", s);
        if not h:
            if out: out[-1]["w"] += " " + " ".join(s)
            continue
        if not s: print(L["line"], "extra:", [x["w"] for x in h]); continue
        if any(ch.isdigit() for x in h for ch in x["w"]):
            for i in range(len(s)):                     # a clock time inside the block?
                for m in (3, 2):
                    t = clock([k(x) for x in s[i:i + m]]) if i + m <= len(s) else None
                    if t:
                        for x in h:
                            if re.sub(r"\D", "", x["w"]) == t.replace(":", ""): x["w"] = " " + t + re.sub(r"^[\w'-]*", "", s[i + m - 1])
            out += h; print(L["line"], "numbers:", s, "->", [x["w"] for x in h]); continue
        t0, t1 = h[0]["s"], h[-1]["e"]; z = [max(1, len(x)) for x in s]; t = t0        # spread the script's words over the same time
        print(L["line"], [x["w"].strip() for x in h], "->", s)
        for x, q in zip(s, z): e = t + (t1 - t0) * q / sum(z); out.append({"w": " " + x, "s": round(t, 2), "e": round(e, 2), "p": 1.0}); t = e
    L["words"] = out
json.dump(J, open(P, "w", encoding="utf-8"), ensure_ascii=False)
