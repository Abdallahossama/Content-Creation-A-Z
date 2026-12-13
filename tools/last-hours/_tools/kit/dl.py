"""uv run --no-project python dl.py <key>   download every row of research/assets.md (first URL per row) into media/. Resumable."""
import re, os, sys, time, subprocess, shutil; from K import *
R = root(sys.argv[1]); M = R + "media/"; os.makedirs(M, exist_ok=True); SKIP = set(sys.argv[2:])
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"; UAW = "TheLastHoursResearch/1.0 (documentary research; one file at a time) curl/8"
rows = []
for l in re.split(r"\n## .*(?:EXCLU|Exclu|exclu|X\. )", open(R + "research/assets.md", encoding="utf-8").read())[0].splitlines():
    m = re.match(r"\|\s*\**([A-Z]+\d+[a-z]?)\**\s*\|(.*)", l)
    if not m or m.group(1) in SKIP or m.group(1) in [r[0] for r in rows]: continue
    c = [x.strip() for x in l.strip().strip("|").split("|")]; u = re.findall(r"https?://[^\s|)\]>`]+", l)
    if u:                                                  # Wikimedia asks bulk users for its standard thumbnail sizes, not originals
        w = re.search(r"(\d{3,5})\s*[×x]\s*\d{3,5}", l); o = re.match(r"(https://upload\.wikimedia\.org/wikipedia/(?:commons|en))/(\w/\w\w)/([^/]+)$", u[0])
        if w and o and int(w.group(1)) > 1280 and not u[0].lower().endswith((".ogv", ".ogg", ".pdf", ".webm")):
            z = next((k for k in (3840, 1920, 1280, 960, 500) if k < int(w.group(1))), None); n = o.group(3); tif = n.lower().endswith((".tif", ".tiff"))
            if z: u[0] = f"{o.group(1)}/thumb/{o.group(2)}/{n}/{'lossy-page1-' if tif else ''}{z}px-{n}{'.jpg' if tif else ''}"
    if u: rows.append((m.group(1), u[0], re.sub(r"[^a-z0-9]+", "_", c[1].replace("*", "").lower())[:40].strip("_")))
print(len(rows), "rows")
def kind(p):
    if not os.path.exists(p) or os.path.getsize(p) < 3000: return None
    h = open(p, "rb").read(16)
    for a, b, e in ((0, b"\xff\xd8\xff", "jpg"), (0, b"\x89PNG", "png"), (0, b"%PDF", "pdf"), (4, b"ftyp", "mp4"), (0, b"II*\0", "tif"), (0, b"MM\0*", "tif"), (0, b"GIF8", "gif"), (0, b"\x1aE\xdf\xa3", "webm"), (0, b"OggS", "ogv"), (0, b"ID3", "mp3"), (0, b"\x30\x26\xb2\x75", "wmv"), (0, b"\xff\xfb", "mp3")):
        if h[a:a + len(b)] == b: return e
    return ("webp" if h[8:12] == b"WEBP" else "wav") if h[:4] == b"RIFF" else None
done = {}; rows.sort(key=lambda r: ("wikimedia" in r[1], r[0]))
ONLY = os.environ.get("ONLY", "")
for rid, url, desc in rows:
    if ONLY and (ONLY == "wm") != ("wikimedia" in url): continue
    if any(f.startswith(rid + "_") for f in os.listdir(M)): continue
    if url in done: shutil.copy(done[url], M + rid + "_" + desc + os.path.splitext(done[url])[1]); continue
    tmp = M + "_tmp"; wm = "wikimedia" in url; code = k = "?"
    for a in range(4):
        code = subprocess.run(["curl", "-sL", "--max-time", "900", "-A", UAW if wm else UA, "-o", tmp, "-w", "%{http_code}", url], capture_output=True, text=True).stdout.strip(); k = kind(tmp)
        if code == "200" and k: break
        time.sleep((600 if wm and code == "429" else 5) * (a + 1))
    if not (code == "200" and k): print("FAIL", rid, code, k, url[:120], flush=True); continue
    out = M + rid + "_" + desc + "." + k; os.replace(tmp, out); done[url] = out; print("ok", rid, k, round(os.path.getsize(out) / 1e6, 2), "MB", flush=True); time.sleep(12 if wm else 1)
print("DONE")
