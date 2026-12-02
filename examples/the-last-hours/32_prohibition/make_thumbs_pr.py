"""File 32 Prohibition thumbnails in the approved Full Story look (make_omar3 layer order): city -> sky -> fireball ->
real men BEHIND Noah (Capone, Volstead, Izzy, Ness; no women) -> Noah -> "THE FULL | PROHIBITION | STORY".
  F:/thumbkit/venv/Scripts/python.exe make_thumbs_pr.py"""
import os, sys, glob
sys.path.insert(0, "D:/why habibi/_newchannel/_rethumb_nov27")
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import make_omar as O, make_omar3 as O3
HERE = os.path.dirname(os.path.abspath(__file__)); MED = "D:/why habibi/_newchannel/32_prohibition/media/"
OUT = "D:/why habibi/_newchannel/32_prohibition/export/thumbnails/"; os.makedirs(OUT, exist_ok=True)
LG = "F:/thumbkit/fonts/LuckiestGuy-Regular.ttf"

def wordmark(path, text="PROHIBITION", col=(255, 196, 46)):
    f = ImageFont.truetype(LG, 200); w = int(f.getlength(text)) + 60
    im = Image.new("RGBA", (w, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((30, 20), text, font=f, fill=col + (255,), stroke_width=14, stroke_fill=(20, 10, 5, 255))
    im = im.crop(im.split()[3].getbbox()); im.save(path); return path

def man(c, name, h, x, ybottom, flip=False, rot=0, warm=True):
    im = Image.open(os.path.join(HERE, name + ".png")).convert("RGBA"); im = im.crop(im.split()[3].getbbox())
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
    r, g, b, a = im.split(); gray = Image.merge("RGB", (r, g, b)).convert("L")
    rgb = Image.merge("RGB", (gray.point(lambda v: min(255, int(v * 1.08 + 12))), gray.point(lambda v: int(v * 0.98 + 4)), gray.point(lambda v: int(v * 0.85)))) if warm else Image.merge("RGB", (gray,) * 3)
    rgb = ImageEnhance.Contrast(rgb).enhance(1.15)
    im = Image.merge("RGBA", (*rgb.split(), a))
    pad = 40; big = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0)); big.alpha_composite(im, (pad, pad))
    if rot: big = big.rotate(rot, Image.BICUBIC, expand=True)
    sh = Image.new("RGBA", big.size, (0, 0, 0, 0)); sh.putalpha(big.split()[3].filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.55)))
    X, Y = int(x - big.width / 2), int(ybottom - big.height + pad)
    c.alpha_composite(sh, (X + 10, Y + 10)); c.alpha_composite(big, (X, Y))

city = (glob.glob(MED + "C4_*"))[0]
mark = wordmark(os.path.join(HERE, "wordmark.png"))
res = []
for nm, pose, sd in (("PR_A", "master", 61), ("PR_B", "shock_s7", 62)):
    c = O3.city_sky(city, (12, 8, 30), (70, 40, 60), moon_at=(1080, 90), seed=sd, bright=0.8)
    O3.explosion(c, sd)
    man(c, "izzy", 430, 200, 520, rot=4); man(c, "ness", 450, 1090, 540, flip=True, rot=-4)
    man(c, "volstead", 620, 300, 820); man(c, "capone", 660, 990, 850, flip=True)
    O.noah(c, pose, 690)
    O.logo_row(c, mark, "THE FULL", "STORY", 100, 615, lw=480)
    p = OUT + nm + ".jpg"; O.save(c, p); res.append(p); print(p)
ims = [Image.open(p).resize((640, 360)) for p in res]; S = Image.new("RGB", (1280, 360))
for i, im in enumerate(ims): S.paste(im, (i * 640, 0))
S.save(OUT + "_sheet.jpg", quality=90)
