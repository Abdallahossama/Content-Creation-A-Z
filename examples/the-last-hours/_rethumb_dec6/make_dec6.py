"""Dec 6 2026: new funny-doc brand thumbnails (look of FINAL_THEY_BANNED_BEER / FINAL_RIVER_OF_BLOOD) for the 5 queued files.
famous real face huge left -> Noah centre (full hat) in front of a fireball -> real scene right -> 2-colour Luckiest Guy words -> small stamp.
  E:/AskHabibiAI/venv-chatterbox/Scripts/python.exe make_dec6.py [names]"""
import sys, math, random
sys.path.insert(0, "D:/why habibi/_newchannel/_rethumb_nov27")
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops
import make_omar as O, make_omar2 as O2
O2.SP = "D:/why habibi/_newchannel/_rethumb_dec6/media/"
W, H = 1280, 720; R = "D:/why habibi/_newchannel/_rethumb_dec6/"; M = R + "media/"; OUT = R + "out/"
class _O3: pass
O3=_O3()
def city_sky(city, sky_top, sky_mid, horizon=0.62, fy=0.85, stars=True, moon_at=None, seed=1, bright=1.0):
    c = O2.cover(Image.open(city).convert("RGB"), 0.5, fy); c = ImageEnhance.Brightness(c).enhance(bright).convert("RGBA")
    sky = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(sky); hy = int(H * horizon)
    for y in range(H):
        t = min(1, y / hy); col = tuple(int(sky_top[i] * (1 - t) + sky_mid[i] * t) for i in range(3))
        a = 255 if y < hy * 0.8 else int(255 * max(0, 1 - (y - hy * 0.8) / (hy * 0.35)))
        d.line((0, y, W, y), fill=col + (a,))
    c.alpha_composite(sky); c.alpha_composite(O2.noise_clouds(seed, (120, 130, 190), 90))
    if stars: O2.stars(c, seed, 260)
    if moon_at: O2.moon(c, *moon_at, 44)
    return c

def explosion(c, seed, big=620):
    O2.fire_photo(c, W // 2, 270, big)                                      # main fireball behind the head/back
    O2.fire_photo(c, W // 2 - 300, 330, int(big * 0.55)); O2.fire_photo(c, W // 2 + 300, 320, int(big * 0.6))
    random.seed(seed); deb = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(deb); cx, cy = W // 2, 270
    for _ in range(140):
        a = random.uniform(0, 2 * math.pi); dist = random.uniform(150, 650); x, y = cx + math.cos(a) * dist * 1.3, cy + math.sin(a) * dist * 0.8
        s = random.uniform(4, 18); rot = random.uniform(0, math.pi)
        dd.polygon([(x + s * math.cos(rot + k * 2.1) * random.uniform(0.5, 1.2), y + s * math.sin(rot + k * 2.1) * random.uniform(0.5, 1.2)) for k in range(3)], fill=(25, 18, 14, 235))
    for _ in range(260):
        a = random.uniform(0, 2 * math.pi); dist = random.uniform(80, 700); x, y = cx + math.cos(a) * dist * 1.3, cy + math.sin(a) * dist * 0.8; e = random.choice([1, 2, 2, 3])
        dd.ellipse((x - e, y - e, x + e, y + e), fill=(255, random.randint(150, 230), 80, 230))
    c.alpha_composite(deb)

O3.city_sky=city_sky; O3.explosion=explosion
LG = "F:/thumbkit/fonts/LuckiestGuy-Regular.ttf"; MB = "F:/thumbkit/fonts/Montserrat-Black.ttf"

def flag(c, top_alpha=200):
    w, h = 2800, 1520; f = Image.new("RGB", (w, h)); d = ImageDraw.Draw(f)
    for i in range(13): d.rectangle((0, i * h / 13, w, (i + 1) * h / 13), fill=(200, 30, 45) if i % 2 == 0 else (245, 245, 245))
    cw, ch = int(w * .4), int(h * 7 / 13); d.rectangle((0, 0, cw, ch), fill=(25, 40, 110))
    for r in range(9):
        for k in range(6 if r % 2 == 0 else 5):
            x = cw * (k * 2 + (1 if r % 2 == 0 else 2)) / 12; y = ch * (r + 1) / 10
            d.polygon([(x + (34 if q % 2 == 0 else 14) * math.sin(q * math.pi / 5), y - (34 if q % 2 == 0 else 14) * math.cos(q * math.pi / 5)) for q in range(10)], fill="white")
    a = np.asarray(f); o = np.zeros_like(a)
    for x in range(w):
        p = math.sin(x / 300); o[:, x] = np.clip(np.roll(a[:, x], int(32 * p), 0) * (.78 + .22 * math.cos(x / 300)), 0, 255)
    f = Image.fromarray(o).crop((80, 60, w - 80, h - 60)).resize((W, H), Image.LANCZOS).convert("RGBA"); m = Image.new("L", (W, H), 0); g = ImageDraw.Draw(m)
    for y in range(H): g.line((0, y, W, y), fill=int(top_alpha * max(0, 1 - max(0, y - 330) / 240)))
    f.putalpha(m); c.alpha_composite(f)

def man(c, name, h, x, top, tint=(1.1, .97, .82), crop=None, con=1.25, glow=(255, 150, 40), sharpen=True, fade_r=0):
    im = Image.open(M + name).convert("RGBA")
    if crop: w0, h0 = im.size; im = im.crop((int(w0 * crop[0]), int(h0 * crop[1]), int(w0 * crop[2]), int(h0 * crop[3])))
    r_, g_, b_, a = im.split(); a = a.point(lambda v: 0 if v < 50 else min(255, int((v - 50) * 1.4))); im.putalpha(a)
    im = im.crop(a.point(lambda v: 255 if v > 60 else 0).getbbox())
    im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS); a = im.split()[3]
    if fade_r:
        aa = np.asarray(a).astype(float); ramp = np.clip((im.width - 1 - np.arange(im.width)) / fade_r, 0, 1); a = Image.fromarray((aa * ramp[None, :]).astype(np.uint8)); im.putalpha(a)
    g = ImageEnhance.Contrast(im.convert("L")).enhance(con)
    if sharpen: g = g.filter(ImageFilter.UnsharpMask(2, 90, 2))
    im = Image.merge("RGBA", [g.point(lambda v, k=k: min(255, int(v * k))) for k in tint] + [a])
    gl = Image.new("RGBA", (im.width + 120, im.height + 120), glow + (0,)); mm = Image.new("L", gl.size, 0); mm.paste(a, (60, 60)); gl.putalpha(mm.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * .9)))
    X = int(x - im.width / 2); L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); L.paste(gl, (X - 60, top - 60)); L2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); L2.paste(im, (X, top))
    c.alpha_composite(L); c.alpha_composite(L2)

def card(c, name, h, x, top, rot, crop=None, tint=(1.08, 1.0, .88)):
    """rectangular real photo (mugshot) with a paper border, tilted"""
    im = Image.open(M + name).convert("RGB")
    if crop: w0, h0 = im.size; im = im.crop((int(w0 * crop[0]), int(h0 * crop[1]), int(w0 * crop[2]), int(h0 * crop[3])))
    im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS); g = ImageEnhance.Contrast(im.convert("L")).enhance(1.3).filter(ImageFilter.UnsharpMask(3, 120, 2))
    im = Image.merge("RGB", [g.point(lambda v, k=k: min(255, int(v * k))) for k in tint]); b = 14
    fr = Image.new("RGBA", (im.width + 2 * b, im.height + 2 * b), (240, 232, 212, 255)); fr.paste(im, (b, b))
    fr = fr.rotate(rot, Image.BICUBIC, expand=True); a = fr.split()[3]
    sh = Image.new("RGBA", fr.size, (0, 0, 0, 0)); sh.putalpha(a.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * .7)))
    gl = Image.new("RGBA", fr.size, (255, 150, 40, 0)); gl.putalpha(a.filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * .6)))
    X = int(x - fr.width / 2)
    for lay, off in ((gl, (0, 0)), (sh, (10, 12)), (fr, (0, 0))): c.alpha_composite(lay, (X + off[0], top + off[1]))

def noah(c, pose, h, rim=(255, 210, 120)):
    im = Image.open(M + "noah_" + pose + "_full.png").convert("RGBA"); r_, g_, b_, a_ = im.split(); a_ = a_.point(lambda v: 0 if v < 40 else v); im.putalpha(a_); im = im.crop(a_.getbbox())
    im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
    a = im.split()[3]; inner = ImageChops.subtract(a, a.filter(ImageFilter.MinFilter(9))).filter(ImageFilter.GaussianBlur(2))
    lit = Image.composite(Image.blend(im.convert("RGB"), Image.new("RGB", im.size, rim), 0.6), im.convert("RGB"), inner)
    im = Image.merge("RGBA", (*lit.split(), a)); pd = Image.new("RGBA", (im.width + 120, im.height + 120), (0, 0, 0, 0)); pd.alpha_composite(im, (60, 60))
    im = O.outline(pd, (15, 10, 20), 4, glow=rim); c.alpha_composite(im, (W // 2 - im.width // 2, H - im.height + 90))

def stamp(c, x, y, t, s=36, rot=-8, col=(205, 20, 25)):
    f = ImageFont.truetype(MB, s); w = int(f.getlength(t)); im = Image.new("RGBA", (w + 70, s + 62), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, w + 65, s + 57), 14, fill=(255, 250, 240, 235), outline=col + (255,), width=8); d.text(((w + 70) / 2, (s + 62) / 2), t, font=f, fill=col + (255,), anchor="mm")
    im = im.rotate(-rot, Image.BICUBIC, expand=True); c.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))

def words(c, a, b, col2=(255, 40, 40), y=650):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(lay)
    for yy in range(480, H): g.line((0, yy, W, yy), fill=(5, 3, 10, int(225 * min(1, (yy - 480) / 130))))
    c.alpha_composite(lay); d = ImageDraw.Draw(c); sz = 150
    while True:
        f = ImageFont.truetype(LG, sz); w = f.getlength(a + " ") + f.getlength(b)
        if w < 1170: break
        sz -= 3
    x = (W - w) / 2
    for t, cl in ((a + " ", (255, 255, 255)), (b, col2)): d.text((x, y), t, font=f, fill=cl, anchor="lm", stroke_width=13, stroke_fill=(10, 4, 8)); x += f.getlength(t)

def save(c, nm):
    p = OUT + nm + "_F.jpg"; O.save(c, p); return p

def goering():
    c = O3.city_sky(M + "gor_trial.jpg", (30, 4, 8), (190, 70, 25), horizon=.6, fy=.3, stars=False, seed=61, bright=.55); O3.explosion(c, 61, big=600)
    man(c, "cut_guard.png", 560, 1085, 150, tint=(1.0, .97, .9), con=1.15)
    man(c, "cut_gor.png", 700, 230, 20, tint=(1.12, 1.0, .86), fade_r=90)
    noah(c, "shock_s9", 600); stamp(c, 1140, 92, "SUICIDE WATCH", s=30)
    words(c, "WHO HELPED", "HIM?!", col2=(255, 205, 40)); return save(c, "goering")

def alcatraz46():
    c = O3.city_sky(M + "alc_11.jpg", (40, 6, 8), (235, 105, 30), horizon=.55, fy=.6, stars=False, seed=62, bright=.75); O3.explosion(c, 62, big=640)
    man(c, "cut_cst.png", 470, 1075, 150, tint=(1.05, .97, .88), crop=(0, .07, 1, 1), con=1.2)
    man(c, "cut_cretzer.png", 690, 215, 25, tint=(1.12, 1.0, .86))
    noah(c, "shock_s9", 600); stamp(c, 1150, 92, "MAY 2, 1946", s=30)
    words(c, "48 HOURS", "OF WAR"); return save(c, "alcatraz46")

def indy():
    c = O3.city_sky(M + "ind_ship.jpg", (14, 10, 30), (200, 80, 30), horizon=.5, fy=.7, stars=False, seed=63, bright=.6); flag(c, 150); O3.explosion(c, 63, big=560)
    O2.fire_photo(c, 1060, 300, 380)
    card(c, "ind_ship.jpg", 250, 1060, 150, -6, crop=(.12, .22, .95, .72), tint=(1.05, 1.0, .92))
    man(c, "cut_mcvay.png", 690, 225, 25, tint=(1.1, 1.0, .88))
    noah(c, "serious_s9", 600); stamp(c, 1150, 92, "JULY 30, 1945", s=30)
    words(c, "800 MEN.", "SHARKS."); return save(c, "indianapolis")

def coleroe():
    c = O3.city_sky(M + "alc_11.jpg", (18, 24, 44), (120, 130, 150), horizon=.5, fy=.62, stars=False, seed=64, bright=.8); flag(c, 140); O3.explosion(c, 64, big=520)
    fog = O2.noise_clouds(9, (225, 230, 240), 150); c.alpha_composite(fog)
    card(c, "cr_roe.png", 330, 1080, 120, -6, crop=(.5, 0, 1, .86)); card(c, "cr_cole.png", 420, 215, 40, 5, crop=(.535, 0, 1, .86))
    noah(c, "think_s9", 600); stamp(c, 1150, 92, "ESCAPED", s=34)
    words(c, "INTO THE", "FOG", col2=(255, 205, 40)); return save(c, "cole_roe")

def flannan():
    base = M + ("fl_cliffs.jpg" if __import__("os").path.exists(M + "fl_cliffs.jpg") else "cr_fog.jpg")
    c = O3.city_sky(base, (6, 10, 28), (60, 70, 110), horizon=.5, fy=.7, stars=True, seed=65, bright=.6); O3.explosion(c, 65, big=520)
    card(c, "fl_cliffs.jpg", 330, 1095, 150, -6, crop=(0, .1, 1, .88), tint=(.95, 1.0, 1.08))
    man(c, "cut_light.png", 700, 225, 15, tint=(1.0, .98, .95), con=1.1, glow=(255, 220, 140), sharpen=False)
    noah(c, "shock_s9", 600); stamp(c, 1150, 92, "DEC 1900", s=32)
    words(c, "THE LAMP", "WENT OUT", col2=(255, 205, 40)); return save(c, "flannan")

if __name__ == "__main__":
    JOBS = {"goering": goering, "alcatraz46": alcatraz46, "indianapolis": indy, "cole_roe": coleroe, "flannan": flannan}
    names = sys.argv[1:] or list(JOBS)
    res = [JOBS[n]() for n in names]; print(res)
    import glob
    fs = [OUT + n + "_F.jpg" for n in JOBS if __import__("os").path.exists(OUT + n + "_F.jpg")]
    S = Image.new("RGB", (3 * 650, 2 * 370 + 200), (20, 20, 20))
    for i, p in enumerate(fs):
        S.paste(Image.open(p).resize((640, 360)), ((i % 3) * 650, (i // 3) * 370))
        S.paste(Image.open(p).resize((320, 180)), (10 + i * 330, 2 * 370 + 10))
    S.save(OUT + "SHEET_dec6.jpg", quality=90)
