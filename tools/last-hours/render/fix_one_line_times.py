"""Re-time vo_words.json after re-voicing ONE line: recompute line starts from the exact-zero gaps, shift every other line by its
start delta, whisper only the re-voiced line.   python fix43.py 43"""
import sys, json, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
L = int(sys.argv[1]); V = "D:/why habibi/_newchannel/31_cartoon_network/vo/"
full, sr = sf.read(V + "cn_vo_chatterbox.wav", dtype="float32")
if full.ndim > 1: full = full.mean(1)
z = np.concatenate([[False], full == 0.0, [False]]).astype(np.int8); d = np.diff(z)
GAPS = [(a, b) for a, b in zip(np.where(d == 1)[0], np.where(d == -1)[0]) if b - a >= int(0.3 * sr)]
W = json.load(open(V + "vo_words.json", encoding="utf-8")); assert len(GAPS) == len(W), (len(GAPS), len(W))
STARTS = [0] + [g[1] for g in GAPS[:-1]]
for i, item in enumerate(W):
    ns = STARTS[i] / sr; dl = ns - item["start"]
    if i != L and abs(dl) > 1e-4:
        item["start"] = ns
        for w in item["words"]: w["s"] += dl; w["e"] += dl
a = full[STARTS[L]: GAPS[L][0]]; a16 = np.interp(np.arange(int(len(a) * 16000 / sr)) / 16000, np.arange(len(a)) / sr, a).astype(np.float32)
wm = WhisperModel("medium.en", device="cpu", compute_type="int8", cpu_threads=8)
segs, _ = wm.transcribe(a16, word_timestamps=True, beam_size=5, condition_on_previous_text=False)
t0 = STARTS[L] / sr; ws = [{"w": w.word, "s": t0 + w.start, "e": t0 + w.end, "p": w.probability} for s in segs for w in s.words]
W[L] = {"line": L, "start": t0, "words": ws}; print(L, " ".join(w["w"] for w in ws))
json.dump(W, open(V + "vo_words.json", "w", encoding="utf-8"), ensure_ascii=False)
