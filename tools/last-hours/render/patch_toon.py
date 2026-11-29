"""Omar-vibe patch for the Qany-format files (owner 27 Nov: "forget the Last Hours documentary style for these, copy his vibe",
"use images of the cartoons you mention", "when my face / Noah waving shows, put the subtitles next to it").
Run AFTER build_render_saddam.py <key> and the Noah patch (patch_dw29-style).
  python patch_toon.py <render_path>
Adds:  TOON(rid, num=None, sub=None, red=False) shot = Omar money/poster card (image big on the left with glow over a blurred
       coloured copy of itself, optional big green/red number + label on the right).
       Captions beside Noah during host cutaways (right side, bigger, wrapped).
       No film grain, no typewriter date badges, no on-screen source tags (credits stay in the description)."""
import sys
P = sys.argv[1]; s = open(P, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:70], s.count(a)); s = s.replace(a, b)

# 1) TOON constructor + frame
rep('def COUNTER(steps, sub, bg, red=False, size=420):',
    'def TOON(rid, num=None, sub=None, red=False): return ("toon", dict(rid=rid, num=num, sub=sub, red=red))\n'
    'def COUNTER(steps, sub, bg, red=False, size=420):')
rep('def counter_frame(a, t, t0, t1):', '''_TOONC = {}
def toon_frame(a, t, t0, t1):
    rid = a["rid"]
    ck = (rid, bool(a["num"]))
    if ck not in _TOONC:
        src = Image.open(P(rid)).convert("RGBA"); rgb = src.convert("RGB")
        cut = src.split()[3].getextrema()[0] < 250                                # cut-out or logo: bright sky photo backdrop instead of a black blur
        if cut: rgb = Image.open("D:/why habibi/_newchannel/_tools/toon_sky.jpg").convert("RGB")
        s_ = max(W / rgb.width, H / rgb.height) * 1.15; bg = rgb.resize((int(rgb.width * s_), int(rgb.height * s_)), Image.BICUBIC)
        bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H)).filter(ImageFilter.GaussianBlur(28))
        bg = ImageEnhance.Brightness(ImageEnhance.Color(bg).enhance(1.6)).enhance(0.8 if cut else 0.45).convert("RGBA")
        hmax = int(H * 0.78) if a["num"] else int(H * 0.82); s2 = min(hmax / src.height, (W * (0.46 if a["num"] else 0.8)) / src.width)
        card = src.resize((int(src.width * s2), int(src.height * s2)), Image.LANCZOS)
        if src.mode == "RGBA" and src.split()[3].getextrema()[0] < 250: m = card.split()[3]
        else:
            m = Image.new("L", card.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, card.width - 1, card.height - 1), 26, fill=255); card.putalpha(m)
        glow = Image.new("RGBA", (card.width + 160, card.height + 160), (255, 220, 140, 0)); gm = Image.new("L", glow.size, 0); gm.paste(m, (80, 80))
        glow.putalpha(gm.filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.75)))
        _TOONC[ck] = (bg, card, glow)
    bg, card, glow = _TOONC[ck]; u = clamp01((t - t0) / max(t1 - t0, 1e-6)); k = 1.0 + 0.06 * u
    c = bg.resize((int(W * k), int(H * k)), Image.BILINEAR).crop((int(W * (k - 1) / 2), int(H * (k - 1) / 2), int(W * (k - 1) / 2) + W, int(H * (k - 1) / 2) + H))
    pop = min(1.0, (t - t0) / 0.32); sc = 0.82 + 0.18 * (1 - (1 - pop) ** 3) + 0.03 * u
    cd = card.resize((max(1, int(card.width * sc)), max(1, int(card.height * sc))), Image.BICUBIC)
    gl = glow.resize((max(1, int(glow.width * sc)), max(1, int(glow.height * sc))), Image.BICUBIC)
    cx = W * (0.30 if a["num"] else 0.5); cy = H * 0.47
    c.alpha_composite(gl, (int(cx - gl.width / 2), int(cy - gl.height / 2))); c.alpha_composite(cd, (int(cx - cd.width / 2), int(cy - cd.height / 2)))
    if a["num"]:
        v = ease(clamp01((t - t0 - 0.25) / 0.35)); col = (255, 80, 80) if a["red"] else (90, 235, 120)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); f = L.font(COND, 190); fs = L.font(COND, 54)
        while f.getlength(a["num"]) > W * 0.42 and f.size > 90: f = L.font(COND, f.size - 10)
        x = W * 0.76; y = H * 0.42 + (1 - v) * 60
        d.text((x, y), a["num"], font=f, fill=col + (int(255 * v),), anchor="mm", stroke_width=10, stroke_fill=(0, 0, 0, int(255 * v)))
        if a["sub"]: d.text((x, y + 150), a["sub"], font=fs, fill=(255, 255, 255, int(255 * v)), anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0, int(255 * v)))
        c.alpha_composite(lay)
    return c

def counter_frame(a, t, t0, t1):''')
rep('    elif kind == "counter": c = counter_frame(a, t, t0, t1)', '    elif kind == "counter": c = counter_frame(a, t, t0, t1)\n    elif kind == "toon": c = toon_frame(a, t, t0, t1)')

# 2) captions beside Noah during host cutaways
rep('def draw_caps(c, t):\n    global CAP_F\n    if NO_BOTTOM', 'def draw_caps(c, t, side=False):\n    global CAP_F\n    if side: return draw_caps_side(c, t)\n    if NO_BOTTOM')
rep('# ------------------------------------------------------------------ one archive-film finish', '''CAP_SF = None
def draw_caps_side(c, t):
    """host cutaway: the caption sits in the empty space beside Noah (right half), bigger, up to 3 lines"""
    global CAP_SF
    if not CAPS or t > VO_END + 0.2: return
    cur = None
    for t0, t1, chk in CAPS:
        if t0 <= t < t1: cur = chk; break
    if not cur: return
    if CAP_SF is None: CAP_SF = L.font(COND, 84)
    f = CAP_SF; sp = f.getlength(" "); maxw = W * 0.40; lines = [[]]; lw = 0
    for tm, w in cur:
        wl = f.getlength(w)
        if lines[-1] and lw + sp + wl > maxw: lines.append([]); lw = 0
        lines[-1].append((tm, w)); lw += (sp if lw else 0) + wl
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); cx = W * 0.70; y0 = H * 0.50 - (len(lines) - 1) * 50
    flat = [x for ln in lines for x in ln]
    for li, ln in enumerate(lines):
        tw = sum(f.getlength(w) for _, w in ln) + sp * (len(ln) - 1); x = cx - tw / 2; y = y0 + li * 100
        for tm, w in ln:
            k = flat.index((tm, w)); nxt = flat[k + 1][0] if k + 1 < len(flat) else tm + 0.6
            col = (255, 204, 0) if tm <= t < nxt else (255, 255, 255)
            d.text((x, y), w, font=f, fill=col + (255,), anchor="lm", stroke_width=7, stroke_fill=(0, 0, 0, 255)); x += f.getlength(w) + sp
    c.alpha_composite(lay)

# ------------------------------------------------------------------ one archive-film finish''')
rep('    draw_caps(c, t)\n    return c', '    draw_caps(c, t, side=(kind == "host"))\n    return c')

# 3) less documentary: no grain, no badges, no source tags
rep('FILM = os.environ.get("LH_FILM", "1") == "1"', 'FILM = os.environ.get("LH_FILM", "0") == "1"')
rep('    if kind not in ("tcard", "end", "host"): draw_badge(c, t)', '    pass                                                       # no typewriter date badges (Omar vibe)')
rep('def tag(c, s):\n    if not s: return', 'def tag(c, s):\n    return                                                     # no on-screen source tags (Omar vibe; credits in the description)\n    if not s: return')
rep("from PIL import Image, ImageDraw, ImageFilter\n", "from PIL import Image, ImageDraw, ImageFilter, ImageEnhance\n")
open(P, "w", encoding="utf-8").write(s); print("toon-patched", P)
