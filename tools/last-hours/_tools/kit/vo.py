"""venv-chatterbox python vo.py <key> [fix <line> ...]   v2 voice: 1-2 sentence chunks, best take by pitch movement + pace. Resumable.
Assembly trims long pauses (inner max 0.30 s, line gap 0.24 s, section gap 0.60 s)."""
import os, sys; os.environ["HF_HOME"] = "E:/AskHabibiAI/hf"; os.environ["HF_HUB_DISABLE_XET"] = "1"; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, soundfile as sf, torch, librosa; torch.set_num_threads(6)
from K import *
fast(); K = sys.argv[1]; O = takes(K); os.makedirs(O + "fx", exist_ok=True); L = lines(root(K) + "vo/vo_tts.txt"); FIX = [int(x) for x in sys.argv[3:]]
m = None
def gen(x, seed, temp):
    global m
    if m is None:
        from chatterbox.tts_turbo import ChatterboxTurboTTS
        m = ChatterboxTurboTTS.from_pretrained(device="cpu"); m.prepare_conditionals("E:/AskHabibiAI/voice/ref_s01_12s.wav")
    torch.manual_seed(seed); w = m.generate(x, temperature=temp).squeeze(0).numpy().astype(np.float32); nz = np.where(np.abs(w) > .01)[0]
    return w[max(0, nz[0] - 600):nz[-1] + 1900] if len(nz) else None
def save(fp, out):
    y = np.concatenate(out); y[y == 0] = 1e-6; sf.write(fp + ".part.wav", y, 24000, subtype="FLOAT"); os.replace(fp + ".part.wav", fp)
GAP = lambda: np.full(int(24000 * .2), 1e-6, np.float32)
for i, (t, _) in enumerate(L):
    if FIX:
        if i not in FIX: continue
        for k in range(5):
            fp = O + f"fx/{i}_{k}.wav"
            if os.path.exists(fp): continue
            out = []
            for j, x in enumerate(chunks(t)):
                w = gen(x, 7000 + 100 * i + 10 * j + k, (.7, .8, .85, .75, .65)[k]); out += [w, GAP()]
            save(fp, out[:-1])
        print("fix", i, flush=True); continue
    fp = O + f"l{i:04d}.wav"
    if os.path.exists(fp): continue
    out = []
    for j, x in enumerate(chunks(t)):
        best = None
        for k in range(4):
            w = gen(x, 1000 * i + 10 * j + k, .9 if k % 2 else .75)
            if w is None: continue
            f0 = librosa.yin(w, fmin=65, fmax=300, sr=24000); r = librosa.feature.rms(y=w)[0]; n = min(len(f0), len(r)); v = f0[:n][r[:n] > .03]
            live = float(np.std(12 * np.log2(v / np.median(v)))) if len(v) > 5 else 0; sc = min(live, 7) - abs(len(x) / (len(w) / 24000) - 16) * .35
            if best is None or sc > best[0]: best = (sc, w)
            if k >= 1 and best[0] > 4: break
        out += [best[1], GAP()]
    save(fp, out[:-1]); print(i, len(L), flush=True)
if FIX: print("FXDONE"); sys.exit()
CAP = int(.30 * 24000); P = []
for i, (t, sec) in enumerate(L):
    y = sf.read(O + f"l{i:04d}.wav", dtype="float32")[0]; idx = np.where(np.abs(y) > .006)[0]; y = y[max(0, idx[0] - 480):idx[-1] + 1500]; q = np.abs(y) > .006
    d = np.diff(np.concatenate([[1], q.astype(np.int8), [1]])); keep = np.ones(len(y), bool)
    for a, b in zip(np.where(d == -1)[0], np.where(d == 1)[0]):
        if b - a > CAP: keep[a + CAP // 2: b - CAP // 2] = False
    y = y[keep]; y[y == 0] = 1e-6; P += [y, np.zeros(int((.60 if sec else .24) * 24000), np.float32)]
a = np.concatenate(P); sf.write(wav(K), a, 24000, subtype="FLOAT"); print("WROTE", len(a) / 24000, flush=True)
