"""Dec 6 2026 v2 (_G): same 5 queued files, owner: Noah NOT forced to the centre -> a different layout per video.
Full-bleed real photo backgrounds, famous face huge, Noah placed where it reads best, words never over a face.
  E:/AskHabibiAI/venv-chatterbox/Scripts/python.exe make_dec6b.py [names]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_dec6 import *   # man, card, stamp, flag, O, O2, O3, W, H, M, OUT, LG

def bg(name, fx=.5, fy=.5, bright=.6, tint=(1.0, 1.0, 1.0), con=1.15, gray=False, vign=.75):
    im = Image.open(M + name).convert("RGB")
    if gray: im = im.convert("L").convert("RGB")
    c = O2.cover(im, fx, fy); c = ImageEnhance.Contrast(c).enhance(con); c = ImageEnhance.Brightness(c).enhance(bright)
    c = Image.merge("RGB", [ch.point(lambda v, k=k: min(255, int(v * k))) for ch, k in zip(c.split(), tint)]).convert("RGBA")
    yy, xx = np.mgrid[0:H, 0:W]; d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    v = Image.fromarray((np.clip((d - .55) / .8, 0, 1) * 255 * vign).astype(np.uint8)); dark = Image.new("RGBA", (W, H), (0, 0, 0, 255)); dark.putalpha(v)
    c.alpha_composite(dark); return c

def noah_at(c, pose, h, x, drop=90, flip=False, rim=(255, 210, 120)):
    im = Image.open(M + "noah_" + pose + "_full.png").convert("RGBA"); a_ = im.split()[3].point(lambda v: 0 if v < 40 else v); im.putalpha(a_); im = im.crop(a_.getbbox())
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS); a = im.split()[3]
    inner = ImageChops.subtract(a, a.filter(ImageFilter.MinFilter(9))).filter(ImageFilter.GaussianBlur(2))
    lit = Image.composite(Image.blend(im.convert("RGB"), Image.new("RGB", im.size, rim), 0.6), im.convert("RGB"), inner)
    im = Image.merge("RGBA", (*lit.split(), a)); pd = Image.new("RGBA", (im.width + 120, im.height + 120), (0, 0, 0, 0)); pd.alpha_composite(im, (60, 60))
    im = O.outline(pd, (15, 10, 20), 4, glow=rim); c.alpha_composite(im, (int(x - im.width / 2), H - im.height + drop))

def block(c, lines, x, y, maxw, anchor="l", sz=140, gap=.92):
    """stacked words: lines = [(text, colour), ...]; anchor l/c/r at x"""
    d = ImageDraw.Draw(c)
    while True:
        f = ImageFont.truetype(LG, sz)
        if max(f.getlength(t) for t, _ in lines) < maxw: break
        sz -= 3
    for t, col in lines:
        w = f.getlength(t); xx = x if anchor == "l" else (x - w / 2 if anchor == "c" else x - w)
        d.text((xx, y), t, font=f, fill=col, anchor="lt", stroke_width=max(8, sz // 11), stroke_fill=(10, 4, 8)); y += int(sz * gap)

def shade(c, x0, y0, x1, y1, a=200, side="b"):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(lay)
    if side == "b":
        for yy in range(y0, y1): g.line((x0, yy, x1, yy), fill=(5, 3, 10, int(a * (yy - y0) / max(1, y1 - y0))))
    elif side == "l":
        for xx in range(x0, x1): g.line((xx, y0, xx, y1), fill=(5, 3, 10, int(a * (1 - (xx - x0) / max(1, x1 - x0)))))
    elif side == "r":
        for xx in range(x0, x1): g.line((xx, y0, xx, y1), fill=(5, 3, 10, int(a * (xx - x0) / max(1, x1 - x0))))
    else:
        for yy in range(y0, y1): g.line((x0, yy, x1, yy), fill=(5, 3, 10, int(a * (1 - (yy - y0) / max(1, y1 - y0)))))
    c.alpha_composite(lay)

def sv(c, nm):
    p = OUT + nm + "_G.jpg"; O.save(c, p); return p

YEL, RED, WHT = (255, 205, 40), (255, 40, 40), (255, 255, 255)

def goering():   # A: Göring huge left-centre in his cell, Noah small bottom-right, words top-right
    c = bg("gor_cell.jpg", .6, .4, bright=.45, tint=(1.15, .8, .7), gray=True)
    O2.fire_photo(c, 1080, 430, 560)
    man(c, "cut_gor.png", 740, 400, 0, tint=(1.12, 1.0, .86), fade_r=60)
    shade(c, 640, 0, W, 300, 170, side="t")
    block(c, [("WHO", WHT), ("HELPED HIM?!", YEL)], 1250, 30, 600, anchor="r", sz=150)
    noah_at(c, "think_s9", 470, 1085, drop=60)
    stamp(c, 150, 70, "SUICIDE WATCH", s=28, rot=6); return sv(c, "goering")

def alcatraz46():   # B: real battle photo full bleed, Cretzer huge right, Noah left, words bottom
    c = bg("alc_battle.jpg", .5, .35, bright=.75, tint=(1.25, .85, .6), gray=True, con=1.3)
    O2.fire_photo(c, 640, 250, 520); O2.fire_photo(c, 330, 300, 300)
    man(c, "cut_cretzer.png", 700, 1010, 10, tint=(1.12, 1.0, .86))
    noah_at(c, "shock_s9", 500, 330, drop=20)
    shade(c, 0, 470, W, H, 235)
    block(c, [("48 HOURS ", WHT)], 40, 560, 700, sz=130); block(c, [("OF WAR", RED)], 1240, 560, 560, anchor="r", sz=130)
    stamp(c, 640, 70, "MAY 2, 1946", s=30, rot=-4); return sv(c, "alcatraz46")

def indy():   # C: underwater shark full bleed, McVay huge left, ship sinking top-right, Noah right low, words top-left
    c = bg("ind_shark.jpg", .55, .45, bright=.75, tint=(.85, 1.0, 1.15), con=1.2, vign=.6)
    card(c, "ind_ship.jpg", 200, 1020, 40, 9, crop=(.12, .22, .95, .72), tint=(1.05, 1.0, .92))
    man(c, "cut_mcvay.png", 660, 300, 60, tint=(1.1, 1.0, .88), glow=(120, 200, 255))
    noah_at(c, "serious_s9", 420, 1120, drop=50, rim=(150, 210, 255))
    shade(c, 500, 430, W, H, 200)
    block(c, [("800 MEN.", WHT), ("SHARKS.", RED)], 560, 440, 430, sz=120)
    stamp(c, 680, 70, "JULY 30, 1945", s=26, rot=-6); return sv(c, "indianapolis")

def coleroe():   # D: real fog photo, both mugshots big on the left, Noah right, words top-right
    c = bg("cr_fog.jpg", .5, .45, bright=.7, tint=(.92, .98, 1.1), con=1.1, vign=.7)
    c.alpha_composite(O2.noise_clouds(9, (225, 230, 240), 110))
    card(c, "cr_cole.png", 400, 230, 70, 5, crop=(.535, 0, 1, .86)); card(c, "cr_roe.png", 400, 560, 230, -5, crop=(.5, 0, 1, .86))
    noah_at(c, "think_s9", 520, 1060, drop=60, flip=True)
    shade(c, 700, 0, W, 260, 150, side="t")
    block(c, [("INTO THE", WHT), ("FOG", YEL)], 1250, 25, 540, anchor="r", sz=130)
    stamp(c, 420, 640, "ESCAPED", s=34, rot=-8); return sv(c, "cole_roe")

def flannan():   # E: lighthouse tower huge right, cliffs at night, Noah left, words top-left
    c = bg("fl_cliffs.jpg", .5, .65, bright=.5, tint=(.8, .9, 1.15), con=1.2)
    O2.stars(c, 65, 200)
    man(c, "cut_light.png", 720, 1010, 10, tint=(1.0, .98, .95), con=1.1, glow=(255, 220, 140), sharpen=False)
    noah_at(c, "shock_s9", 520, 300, drop=60)
    shade(c, 0, 0, 760, 230, 160, side="t")
    block(c, [("THE LAMP", WHT), ("WENT OUT", YEL)], 40, 25, 660, sz=120)
    stamp(c, 1150, 655, "DEC 1900", s=30, rot=-6); return sv(c, "flannan")

if __name__ == "__main__":
    JOBS = {"goering": goering, "alcatraz46": alcatraz46, "indianapolis": indy, "cole_roe": coleroe, "flannan": flannan}
    names = sys.argv[1:] or list(JOBS); print([JOBS[n]() for n in names])
    fs = [OUT + n + "_G.jpg" for n in JOBS if os.path.exists(OUT + n + "_G.jpg")]
    S = Image.new("RGB", (3 * 650, 2 * 370 + 200), (20, 20, 20))
    for i, p in enumerate(fs):
        S.paste(Image.open(p).resize((640, 360)), ((i % 3) * 650, (i // 3) * 370))
        S.paste(Image.open(p).resize((320, 180)), (10 + i * 330, 2 * 370 + 10))
    S.save(OUT + "SHEET_dec6_G.jpg", quality=90)
