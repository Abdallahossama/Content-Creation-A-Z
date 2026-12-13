"""python sheet.py <key> <prefix letters or ids...>   contact sheet of media/ (clips: 3 frames) -> build/sheet_<name>.jpg"""
import sys, os, glob, subprocess, io; from K import *; from PIL import Image, ImageDraw; Image.MAX_IMAGE_PIXELS = None
R = root(sys.argv[1]); T = []
for f in sorted(glob.glob(R + "media/*"), key=lambda p: (os.path.basename(p)[0], int(re.sub(r"\D", "", os.path.basename(p).split("_")[0]) or 0))):
    b = os.path.basename(f); rid = b.split("_")[0]
    if not any(rid == a or (a.isalpha() and re.sub(r"\d", "", rid) == a) for a in sys.argv[2:]): continue
    if b.startswith("_"): continue
    if f.endswith((".mp4", ".webm", ".ogv", ".wmv")):
        d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout or 5)
        for q in (.08, .5, .9):
            r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(d * q), "-i", f, "-frames:v", "1", "-vf", "scale=360:-2", "-f", "image2pipe", "-c:v", "mjpeg", "-"], capture_output=True).stdout
            if r: T.append((f"{rid} {d*q:.0f}/{d:.0f}s", Image.open(io.BytesIO(r)).convert("RGB")))
    elif f.endswith((".jpg", ".png", ".tif", ".webp", ".gif")):
        im = Image.open(f); s = im.size; im = im.convert("RGB"); im.thumbnail((360, 300)); T.append((f"{rid} {s[0]}x{s[1]}", im))
C = 5; S = Image.new("RGB", (C * 370, ((len(T) + C - 1) // C) * 325), (25, 25, 25)); d = ImageDraw.Draw(S)
for i, (n, im) in enumerate(T): im.thumbnail((360, 300)); S.paste(im, (i % C * 370, i // C * 325)); d.text((i % C * 370 + 4, i // C * 325 + 305), n, fill=(255, 230, 80))
o = R + f"build/sheet_{'_'.join(sys.argv[2:])[:40]}.jpg"; S.save(o, quality=82); print(o, S.size)
