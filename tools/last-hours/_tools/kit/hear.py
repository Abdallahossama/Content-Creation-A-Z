"""uv run --no-project --with faster-whisper --with soundfile --with numpy python -X utf8 hear.py <key> [pick]
pick: whisper chooses the best of the original + fx takes. Default: word timings (vo_words.json) + qa_lines.txt."""
import re, json, difflib, sys, glob, os, shutil, numpy as np, soundfile as sf; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from faster_whisper import WhisperModel; from K import *
fast(); K = sys.argv[1]; R = root(K); T = [l for l, _ in lines(R + "vo_lines.txt")]; W = WhisperModel("medium.en", device="cpu", compute_type="int8", cpu_threads=8)
PROMPT = open(R + "vo/prompt.txt", encoding="utf-8").read().strip() if os.path.exists(R + "vo/prompt.txt") else None
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); TENS = "x x twenty thirty forty fifty sixty seventy eighty ninety".split()
def num(n):
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + (" " + ONES[n % 10] if n % 10 else "")
    if 1100 <= n < 2000: return num(n // 100) + " " + (num(n % 100) if n % 100 else "hundred")
    if n < 1000: return ONES[n // 100] + " hundred" + (" " + num(n % 100) if n % 100 else "")
    if n < 10 ** 6: return num(n // 1000) + " thousand" + (" " + num(n % 1000) if n % 1000 else "")
    return num(n // 10 ** 6) + " million"
def norm(s):
    s = re.sub(r"(\d),(\d)", r"\1\2", s.lower().replace("'", "")); s = re.sub(r"\d+", lambda m: " " + num(int(m.group())) + " ", s); return re.sub(r"[^a-z ]", " ", s.replace(" and ", " ")).split()
def to16(a, sr): return np.interp(np.arange(int(len(a) * 16000 / sr)) / 16000, np.arange(len(a)) / sr, a).astype(np.float32)
def score(a, b): return difflib.SequenceMatcher(None, norm(a), norm(b), autojunk=False).ratio()
if len(sys.argv) > 2:
    O = takes(K)
    for i in sorted({int(os.path.basename(f).split("_")[0]) for f in glob.glob(O + "fx/[0-9]*_*.wav")}):
        best = None
        for f in [O + f"l{i:04d}.wav"] + sorted(glob.glob(O + f"fx/{i}_*.wav")):
            a, sr = sf.read(f, dtype="float32"); h = " ".join(s.text for s in W.transcribe(to16(a, sr), beam_size=5, condition_on_previous_text=False, initial_prompt=PROMPT)[0]); r = score(T[i], h)
            if best is None or r > best[0] + .004: best = (r, f, h)
        print(i, round(best[0], 3), os.path.basename(best[1]), best[2][:200], flush=True)
        if "fx" in best[1].replace(O, ""): shutil.copy(best[1], O + f"l{i:04d}.wav")
    sys.exit()
y, sr = sf.read(wav(K), dtype="float32"); d = np.diff(np.concatenate([[False], y == 0, [False]]).astype(np.int8)); G = [(a, b) for a, b in zip(np.where(d == 1)[0], np.where(d == -1)[0]) if b - a >= .1 * sr]
assert len(G) == len(T), (len(G), len(T)); S = [0] + [g[1] for g in G[:-1]]; out, rep = [], []
for i, line in enumerate(T):
    t = S[i] / sr; end = G[i][0] / sr; ws, txt = [], []
    for sg in W.transcribe(to16(y[S[i]:G[i][0]], sr), word_timestamps=True, beam_size=5, condition_on_previous_text=False, initial_prompt=PROMPT)[0]:
        txt.append(sg.text); ws += [{"w": w.word, "s": round(w.start + t, 3), "e": round(min(w.end + t, end), 3), "p": round(w.probability, 3)} for w in sg.words if w.start + t < end]
    h = " ".join(txt).strip(); r = score(line, h); n = lambda s: re.sub(r"[^a-z0-9]", "", s.lower()); hw = [n(w["w"]) for w in ws]; tw = [n(w) for w in line.split()]
    b = [b for b in difflib.SequenceMatcher(None, tw, hw, autojunk=False).get_matching_blocks() if b.size]
    if b:
        miss = len(tw) - b[-1].a - b[-1].size; hl = b[-1].b + b[-1].size
        if len(hw) - hl > miss + 2 or (miss == 0 and len(hw) > hl): ws = ws[:hl + miss]
    out.append({"line": i, "start": t, "words": ws}); rep.append((r, i, line, h)); print(f"{i:3d} {r:.3f} {h}", flush=True)
json.dump(out, open(R + "vo/vo_words.json", "w", encoding="utf-8"), indent=1)
open(R + "vo/qa_lines.txt", "w", encoding="utf-8").write("".join(f"{i:3d} {r:.3f}\n   SCRIPT: {l}\n   HEARD:  {h}\n" for r, i, l, h in sorted(rep)))
print("LOW:", [(i, round(r, 2)) for r, i, _, _ in sorted(rep) if r < .95])
