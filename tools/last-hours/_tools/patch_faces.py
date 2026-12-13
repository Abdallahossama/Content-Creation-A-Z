"""Owner 29 Nov: "when you bring a photo of someone you centre the photo and forget his face" (Seinfeld cut at the chin).
Face guard for every Ken Burns shot: detect the largest face (OpenCV Haar, cached); if the face box is not fully inside the
visible window at the start AND end of the move, re-aim the move at the face (face centre placed ~42% from the top).
  python patch_faces.py <render_path>"""
import sys
P = sys.argv[1]; s = open(P, encoding="utf-8").read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
rep("def frame(t):\n", '''_FACE = {}
def face_box(key, src):
    """largest face in src as fractions (x0, y0, x1, y1), or None"""
    if key not in _FACE:
        import cv2
        g = np.asarray(src.convert("L")); m = min(g.shape); best = None
        cc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
        for (x, y, w, h) in cc.detectMultiScale(g, 1.1, 6, minSize=(max(24, m // 14), max(24, m // 14))):
            if best is None or w * h > best[2] * best[3]: best = (x, y, w, h)
        _FACE[key] = None if best is None else (best[0] / g.shape[1], best[1] / g.shape[0], (best[0] + best[2]) / g.shape[1], (best[1] + best[3]) / g.shape[0])
    return _FACE[key]
def face_aim(src, key, z0, z1, c0, c1):
    if key[0] in globals().get("NOFACE", ()): return c0, c1                                       # hand-framed photos
    fb = face_box(key, src)
    if not fb or (fb[1] + fb[3]) / 2 > 0.75 or not 0.08 < (fb[0] + fb[2]) / 2 < 0.92: return c0, c1     # ignore false hits at the bottom or the edges
    def inside(z, c):
        s_ = max(W / src.width, H / src.height) * z; w, h = W / s_ / src.width, H / s_ / src.height
        x0 = min(max(c[0] - w / 2, 0), 1 - w); y0 = min(max(c[1] - h / 2, 0), 1 - h)
        return fb[0] >= x0 and fb[2] <= x0 + w and fb[1] >= y0 and fb[3] <= y0 + h * 0.80     # keep the face above the caption band
    if inside(z0, c0) and inside(z1, c1): return c0, c1
    zz = max(z0, z1); s_ = max(W / src.width, H / src.height) * zz; h = H / s_ / src.height
    c = ((fb[0] + fb[2]) / 2, (fb[1] + fb[3]) / 2 + h * 0.08); return c, c
def frame(t):
''')
rep('L.kenburns(src, t, t0, t1, max(a["z"][0], 1.01), max(a["z"][1], 1.01), a["c0"], a["c1"])',
    'L.kenburns(src, t, t0, t1, max(a["z"][0], 1.01), max(a["z"][1], 1.01), *face_aim(src, (a["rid"], a["crop"]), max(a["z"][0], 1.01), max(a["z"][1], 1.01), a["c0"], a["c1"]))')
open(P, "w", encoding="utf-8").write(s); print("face-patched", P)
