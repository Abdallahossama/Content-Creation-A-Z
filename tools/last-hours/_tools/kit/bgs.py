"""bgs.py <key>   every picture id the scenes use that is a clip or a webp gets a still: build/_small_<id>.png (cards and counters can then use it as a background)."""
import sys, os, subprocess; from K import *; from glob import glob; from PIL import Image
R = root(sys.argv[1]); s = open(glob(R + "shots_*.py")[0], encoding="utf-8").read()
for i in sorted(set(re.findall(r'"([A-Z]+\d+(?:p\d+)?)"', s))):
    f = glob(R + f"media/{i}_*"); o = R + f"build/_small_{i}.png"
    if not f or os.path.exists(o): continue
    if f[0].endswith((".mp4", ".mov", ".webm")): subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2", "-i", f[0], "-frames:v", "1", o]); print("clip", i)
    elif open(f[0], "rb").read(4) in (b"RIFF", b"GIF8"): Image.open(f[0]).convert("RGB").save(o); print("still", i)
