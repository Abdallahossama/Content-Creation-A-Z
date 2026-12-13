"""Thumbnails for files 34-36 (Dec 13): famous face / the ship HUGE, 2-3 words that answer the title's question, Noah where he reads best.
Three different concepts per file. PD / CC0 / Pexels images only. venv-chatterbox python make13.py [names]"""
import sys, glob; sys.path.insert(0, "D:/why habibi/_newchannel/_rethumb_dec6")
from make_dec6b import *
Image.MAX_IMAGE_PIXELS = None
N = "D:/why habibi/_newchannel/"; B, L, F = N + "34_whitey_bulger/", N + "35_bin_laden_house/", N + "36_edmund_fitzgerald/"
def pic(ep, rid, crop=None, name=None):
    im = Image.open(glob.glob(ep + f"media/{rid}_*")[0]).convert("RGB")
    if crop: w, h = im.size; im = im.crop((int(w * crop[0]), int(h * crop[1]), int(w * crop[2]), int(h * crop[3])))
    im.thumbnail((2600, 2600)); p = f"t13_{rid}_{ep.split('/')[-2][:2]}{name or ''}.png"; im.save(M + p); return p
def col(c, name, h, x, top, glow=(255, 150, 40), con=1.2, sat=1.1, bright=1.0, crop=None):
    """cut-out in its own colours, with a glow behind"""
    im = Image.open(M + name).convert("RGBA")
    if crop: w, h0 = im.size; im = im.crop((int(w * crop[0]), int(h0 * crop[1]), int(w * crop[2]), int(h0 * crop[3])))
    a = im.split()[3].point(lambda v: 0 if v < 60 else min(255, int((v - 60) * 1.5))); im.putalpha(a); im = im.crop(a.getbbox()); im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS); a = im.split()[3]
    g = ImageEnhance.Brightness(ImageEnhance.Color(ImageEnhance.Contrast(im.convert("RGB")).enhance(con)).enhance(sat)).enhance(bright).filter(ImageFilter.UnsharpMask(3, 80, 2)); im = Image.merge("RGBA", (*g.split(), a))
    m = Image.new("L", (W, H), 0); X = int(x - im.width / 2); m.paste(a, (X, top)); gl = Image.new("RGBA", (W, H), glow + (0,)); gl.putalpha(m.filter(ImageFilter.GaussianBlur(24)).point(lambda v: int(v * .85))); c.alpha_composite(gl)
    l = Image.new("RGBA", (W, H), (0, 0, 0, 0)); l.paste(im, (X, top)); c.alpha_composite(l)
def arrow(c, p0, p1, w=20, col=(255, 35, 35)):
    d = ImageDraw.Draw(c); a = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); q = (p1[0] - 46 * math.cos(a), p1[1] - 46 * math.sin(a))
    for k, f in ((8, (10, 4, 8)), (0, col)):
        d.line((*p0, *q), fill=f, width=w + 2 * k); s = 52 + k * 1.6; t = (p1[0] + k * 1.4 * math.cos(a), p1[1] + k * 1.4 * math.sin(a))
        d.polygon([t, (q[0] + s * .75 * math.cos(a + 1.57), q[1] + s * .75 * math.sin(a + 1.57)), (q[0] + s * .75 * math.cos(a - 1.57), q[1] + s * .75 * math.sin(a - 1.57))], fill=f)
def ring(c, x0, y0, x1, y1, w=13):
    d = ImageDraw.Draw(c); d.ellipse((x0 - 5, y0 - 5, x1 + 5, y1 + 5), outline=(10, 4, 8), width=w + 10); d.ellipse((x0, y0, x1, y1), outline=(255, 35, 35), width=w)
def paper(c, lines, x, y, w, rot, mark=None):
    f = ImageFont.truetype("C:/Windows/Fonts/courbd.ttf", 44); im = Image.new("RGBA", (w, 70 + 62 * len(lines)), (244, 238, 222, 255)); d = ImageDraw.Draw(im)
    for i, t in enumerate(lines):
        if i == mark: d.rectangle((26, 34 + 62 * i, 40 + f.getlength(t), 88 + 62 * i), fill=(255, 225, 60))
        d.text((34, 38 + 62 * i), t, font=f, fill=(30, 26, 24))
    im = im.rotate(rot, Image.BICUBIC, expand=True); sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[3].filter(ImageFilter.GaussianBlur(12)).point(lambda v: int(v * .8)))
    c.alpha_composite(sh, (x + 10, y + 12)); c.alpha_composite(im, (x, y))

def soft(n):
    im = Image.open(M + n).convert("RGBA"); a = im.split()[3]; g = im.convert("L").filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(4)); Image.merge("RGBA", (g, g, g, a)).save(M + "soft_" + n)
soft("cut_obl.png")
def b_A():   # his 2011 face huge, the prison behind: WHO TOLD THEM?
    c = bg(pic(B, "D1"), .5, .5, bright=.42, tint=(.75, .9, 1.25), con=1.25, vign=.8)
    col(c, "cut_wb11.png", 790, 900, -20, glow=(255, 60, 40), con=1.22)
    noah_at(c, "shock_s9", 400, 170, drop=30, fade_b=.6); shade(c, 0, 0, W, 330, 150, side="t")
    block(c, [("WHO TOLD", WHT), ("THEM?!", YEL)], 40, 34, 590, sz=150); stamp(c, 465, 590, "OCT 30, 2018", s=34, rot=-5); return sv(c, "34_A_who_told_them")
def b_B():   # 1959 Alcatraz mugshot vs 2011
    c = bg(pic(B, "C14", (.03, .04, .97, .95)), .5, .5, bright=.6, tint=(.9, 1.0, 1.15), gray=True); r = bg(pic(B, "D1"), .5, .5, bright=.45, tint=(1.3, .55, .5)); c.paste(r.crop((640, 0, W, H)), (640, 0))
    man(c, "cut_wb59.png", 800, 330, 60, tint=(1.05, 1.0, .92), glow=(140, 200, 255)); t = c.crop((0, 0, 640, H)); col(c, "cut_wb11.png", 720, 960, 60, glow=(255, 60, 40)); c.paste(t, (0, 0))
    ImageDraw.Draw(c).rectangle((633, 0, 647, H), fill=(255, 255, 255)); shade(c, 0, 470, W, H, 235)
    block(c, [("SURVIVED", WHT)], 320, 575, 590, anchor="c", sz=125); block(c, [("12 HOURS", RED)], 962, 575, 600, anchor="c", sz=125)
    stamp(c, 130, 60, "ALCATRAZ", s=30, rot=-5, col=(20, 60, 140)); stamp(c, 1145, 60, "HAZELTON", s=30, rot=5); return sv(c, "34_B_survived_12_hours")
def b_C():   # the form: PATIENT STABLE?!
    c = bg(pic(B, "C19", (0, 0, 1, .74)), .5, .4, bright=.4, tint=(1.1, .85, .7)); col(c, "cut_wb11.png", 780, 300, -10, glow=(255, 170, 60))
    paper(c, ["Patient stable and", "no longer has any", "additional follow-ups"], 590, 300, 630, 4, mark=0); block(c, [("2 WORDS", WHT), ("SENT HIM", YEL)], 1250, 30, 640, anchor="r", sz=140)
    stamp(c, 1080, 600, "APPROVED", s=48, rot=-9); return sv(c, "34_C_two_words")

def l_A():   # the model house huge, arrow to the 7-foot balcony wall, his face: WHY SO HIGH?
    c = bg(pic(L, "H7"), .3, .45, bright=.5, tint=(.8, .95, 1.2)); c = c.filter(ImageFilter.GaussianBlur(5))
    col(c, "cut_house.png", 1000, 900, -10, glow=(255, 205, 80), con=1.15, crop=(0, 0, 1, .66)); man(c, "soft_cut_obl.png", 580, 250, 190, crop=(.04, 0, .98, .86), tint=(1.08, 1.0, .88), glow=(255, 60, 40))
    shade(c, 0, 0, W, 260, 170, side="t"); block(c, [("THE HOUSE", WHT), ("TALKED.", YEL)], 40, 24, 640, sz=130); arrow(c, (560, 560), (735, 380)); return sv(c, "35_A_the_house_talked")
def l_B():   # the yard from above, ring on it: WHO IS HE?
    c = bg(pic(L, "H4", (.2, .3, 1, 1)), .5, .5, bright=.85, tint=(.9, 1.05, .9), con=1.3, vign=.6)
    block(c, [("WHO IS", WHT), ("IN THERE?", YEL)], 40, 30, 620, sz=125); noah_at(c, "think_s9", 520, 1080, drop=40); stamp(c, 250, 640, "AUG 2010", s=36, rot=-5); return sv(c, "35_B_who_is_in_there")
def l_C():   # his face + 4 meters: 4 METERS. WHY?
    c = bg(pic(L, "N5"), .5, .5, bright=.45, tint=(.7, 1.0, .8), con=1.3); man(c, "soft_cut_obl.png", 800, 960, -10, crop=(.04, 0, .98, .86), tint=(1.08, 1.02, .9), glow=(255, 60, 40))
    d = ImageDraw.Draw(c)
    for i in range(4):
        x = 60 + i * 138; d.rounded_rectangle((x, 400, x + 122, 590), 16, fill=(205, 210, 214), outline=(20, 20, 24), width=6); d.ellipse((x + 14, 412, x + 108, 506), fill=(245, 248, 250), outline=(40, 44, 50), width=5); d.rectangle((x + 22, 440, x + 100, 474), fill=(18, 20, 24))
        d.text((x + 61, 457), f"0{4 + i}1{7 - i}", font=ImageFont.truetype("C:/Windows/Fonts/courbd.ttf", 30), fill=(255, 225, 90), anchor="mm"); d.rectangle((x + 46, 590, x + 76, 640), fill=(60, 62, 66))
    shade(c, 0, 0, W, 340, 150, side="t"); block(c, [("4 METERS.", WHT), ("1 HOUSE?", YEL)], 40, 40, 600, sz=140); return sv(c, "35_C_four_meters")

def f_A():   # the ship from above on a black sea: 10 MINUTES LEFT
    c = bg("t13_sea.jpg", .5, .5, bright=.62, tint=(.75, .95, 1.15), con=1.25); col(c, "cut_fz.png", 780, 960, -10, glow=(120, 190, 255), con=1.3, bright=1.05)
    shade(c, 0, 0, 760, H, 170, side="l"); block(c, [("10", RED)], 40, 30, 600, sz=330, gap=.8); block(c, [("MINUTES", WHT), ("LEFT", YEL)], 40, 330, 620, sz=150); stamp(c, 270, 665, "NOV 10, 1975", s=34, rot=-3); return sv(c, "36_A_ten_minutes")
def f_B():   # Noah at the radio, the ship: "HOLDING OUR OWN"
    c = bg(pic(F, "A2"), .25, .35, bright=.75, tint=(.8, .95, 1.15), gray=True, con=1.25); shade(c, 0, 400, W, H, 240); noah_at(c, "shock_s9", 520, 1075, drop=40, rim=(150, 210, 255))
    block(c, [("THEIR LAST", WHT), ("5 WORDS", YEL)], 40, 430, 760, sz=150); stamp(c, 1060, 70, "7:10 PM", s=44, rot=5); return sv(c, "36_B_last_5_words")
def f_C():   # the torn lifeboat: NO SOS.
    c = bg(pic(F, "H1"), .5, .35, bright=.85, tint=(1.1, .98, .95), con=1.25, vign=.6); shade(c, 0, 420, W, H, 230)
    block(c, [("NO SOS. ", WHT)], 40, 560, 600, sz=150); block(c, [("29 MEN.", RED)], 1240, 560, 600, anchor="r", sz=150); stamp(c, 1090, 80, "NOV 1975", s=36, rot=5); return sv(c, "36_C_no_sos")

if __name__ == "__main__":
    import shutil, os; J = [b_A, b_B, b_C, l_A, l_B, l_C, f_A, f_B, f_C]; S = Image.new("RGB", (3 * 650, 3 * 480), (20, 20, 20))
    for i, f in enumerate(J):
        p = f(); r, k = divmod(i, 3); im = Image.open(p); S.paste(im.resize((640, 360)), (k * 650, r * 480)); S.paste(im.resize((168, 94)), (k * 650, r * 480 + 370))
        o = (B, L, F)[r] + "export/thumbnails/"; shutil.move(p, o + os.path.basename(p).replace("_G.jpg", ".jpg"))
    S.save(N + "_thumbs_dec13/SHEET.jpg", quality=90)
