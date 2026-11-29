"""The Last Hours #30: Pixar, the $10 million bet (IPO day 29 Nov 1995 -> 3 Feb 1986 deal -> Luxo Jr., Toy Story ->
Disney buys Pixar for $7.4B, 24 Jan 2006 -> slump, Elio 2025 -> Hoppers + Toy Story 5, 2026). OMAR QANY VIBE (owner 27 Nov):
cartoon poster cards (TOON) with green/red numbers, year cards, frequent Noah cutaways with captions beside him, no grain/badges/tags.
Posters/stills only (no film clips), no woman or girl in any image. Facts: research/research.md.
  uv run --no-project --with pillow --with numpy --with soundfile python render_px30.py times | qa [t..] | seg i n | final n | all n | chapters"""
import sys, os, re, json, math, glob, subprocess
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
sys.path.insert(0, "D:/Content-Creation-A-Z/tools/last-hours/mystery-shorts"); sys.path.insert(0, "D:/why habibi/_newchannel"); sys.path.insert(0, "D:/why habibi/_newchannel/02_halloween")
import lastkit as L
import vidclip as VC
from lastkit import W, H, FPS, INK, BONE, RED, STEEL, COND, TYPE, SER, ease, clamp01
sys.path.insert(0, "D:/why habibi/_newchannel/_cta"); import brand_patch as BP; import brand_anim as BA     # The File Keeper (docs/09)
sys.path.insert(0, "D:/why habibi/_newchannel/_tools"); import hostkit as HK      # Noah, the File Keeper (host avatar)
BP.LABEL["px30"] = "FILE 30  ·  PIXAR  ·  THE $10 MILLION BET"; BP.NEXT["px30"] = "A NEW FILE EVERY WEEK"
import mshorts as MS                                   # dark Natural-Earth maps (VMap / map_panel)
MS.PW, MS.PH = W, H; MS._VIG.clear(); MS._STATES = []  # no state lines
Image.MAX_IMAGE_PIXELS = None

ROOT = "D:/why habibi/_newchannel/30_pixar_10_million/"; M = ROOT + "media/"; B = ROOT + "build/"; os.makedirs(B, exist_ok=True)
SFXD = "D:/why habibi/_newchannel/sfx/"; MUS = "D:/why habibi/_music_library/"
LEAD = 0.8; TAIL = 5.0                                   # the File Keeper end card runs under the sign-off
NEXT = os.environ.get("LH_NEXT", "")
ENDL = 184                                                # the File Keeper sign-off line (the end card runs under it)                     # the next file named on the end card (empty: subscribe line)

# ------------------------------------------------------------------ narration timing (exact-zero gaps)
RAW = [l.strip() for l in open(ROOT + "vo_lines.txt", encoding="utf-8") if l.strip()]
LINES = [l for l in RAW if l != "##"]
VOF = os.environ.get("LH_VOF", ROOT + "vo/px_vo_chatterbox.wav")
_vo, VSR = sf.read(VOF, dtype="float32")
if _vo.ndim > 1: _vo = _vo.mean(1)
_z = np.concatenate([[False], _vo == 0.0, [False]]).astype(np.int8); _d = np.diff(_z)
GAPS = [(a, b) for a, b in zip(np.where(_d == 1)[0], np.where(_d == -1)[0]) if b - a >= int(0.3 * VSR)]
assert len(GAPS) == len(LINES), (len(GAPS), len(LINES))
T = [LEAD + (0 if i == 0 else GAPS[i - 1][1]) / VSR for i in range(len(LINES))]
LE = [LEAD + g[0] / VSR for g in GAPS]
VO_END = LEAD + len(_vo) / VSR; DUR = VO_END + TAIL; NF = int(DUR * FPS); del _vo, _z, _d
WORDS = {}
if os.path.exists(ROOT + "vo/vo_words.json"):
    for sg in json.load(open(ROOT + "vo/vo_words.json", encoding="utf-8")):
        WORDS[sg["line"]] = [(w["s"] - sg["start"], w["w"]) for w in sg["words"]]
def wt(line, word, off=0.0):
    for rel, w in WORDS.get(line, []):
        if any(re.sub(r"[^a-z0-9]", "", w.lower()).startswith(x) for x in word.lower().split("|")): return T[line] + rel + off
    return None
def AT(key):
    if isinstance(key, int): return T[key]
    ln, w = key
    if isinstance(w, (int, float)): return T[ln] + w
    tm = wt(ln, w); return tm if tm is not None else T[ln] + 0.3
def KT(key): return AT(key) - (0.12 if isinstance(key, int) else 0.08)


# ------------------------------------------------------------------ assets
def P(rid):
    for f in sorted(glob.glob(B + f"_small_{rid}.png")) + sorted(glob.glob(M + rid + "_*")):
        h = open(f, "rb").read(4)
        if h[:3] == b"\xff\xd8\xff" or h == b"\x89PNG" or h in (b"II*\x00", b"MM\x00*"): return f
    return None
def ORIG(rid):
    for f in sorted(glob.glob(M + rid + "_*")):
        if os.path.isfile(f): return f
    return None
IMG = {}
COLOR = os.environ.get("LH_COLOR", "1") == "1"                 # photos graded like the thumbnails, documents stay paper-toned
def isdoc(rid): return re.fullmatch(r"A\d+p\d+", rid) is not None or rid in ()     # document pages stay paper-toned
def grade_im(im):
    a = np.asarray(im.convert("RGB"), np.float32) / 255; a = np.clip((a - 0.5) * 1.10 + 0.5, 0, 1)
    g = a.mean(2, keepdims=True); a = np.clip(g + (a - g) * 1.15, 0, 1)
    a = a + (1 - g) * 0.10 * np.array([-0.6, 0.15, 0.35], np.float32) + g * 0.06 * np.array([0.5, 0.15, -0.4], np.float32)   # teal shadows, warm highlights
    return Image.fromarray((np.clip(a * 0.94, 0, 1) * 255).astype(np.uint8))
def colour(path, crop=None):
    im = Image.open(path).convert("RGB")
    if crop: im = im.crop(tuple(int(v * s) for v, s in zip(crop, (im.width, im.height, im.width, im.height))))
    return grade_im(im)
def tone(rid, crop=None, rot=0):
    k = (rid, crop)
    if k not in IMG: IMG[k] = colour(P(rid), crop) if COLOR and not isdoc(rid) else L.bw(P(rid), crop)
    return IMG[k]

def prep():
    for f in glob.glob(M + "*"):
        rid = os.path.basename(f).split("_")[0]
        if os.path.exists(B + f"_small_{rid}.png"): continue
        try: im = Image.open(f)
        except Exception: continue
        if max(im.size) > 4200:
            im = im.convert("RGB"); k = 4200 / max(im.size); im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS).save(B + f"_small_{rid}.png")

# documents: paper-toned full pages + OCR line boxes (page pixels of the ORIGINAL scan)
OCR = {}
def ocr(rid):
    if rid not in OCR:
        f = B + f"ocr/{rid}.json"; OCR[rid] = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else []
    return OCR[rid]
def nrm(s): return re.sub(r"[^a-z0-9]", "", s.lower())
def ob(rid, q):
    """box of OCR rows: '12+13' = row indices (<= 3 digits), other fragments = normalized substring; a tuple = a box by hand (page px)"""
    if isinstance(q, tuple): return q
    rows = ocr(rid); bx = []
    for fr in q.split("+"):
        if fr.isdigit() and len(fr) <= 3:
            if int(fr) < len(rows): bx.append(rows[int(fr)]["box"])
            continue
        n = nrm(fr); hit = next((r for r in rows if n and n in nrm(r["text"])), None)
        if hit: bx.append(hit["box"])
    if not bx: return None
    return (min(b[0] for b in bx), min(b[1] for b in bx), max(b[2] for b in bx), max(b[3] for b in bx))
def page_img(rid):
    k = ("doc", rid)
    if k not in IMG:
        im = Image.open(ORIG(rid)).convert("L"); s = min(1.0, 3200 / im.height)
        if s < 1: im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        a = np.asarray(im, np.float32); lo, hi = np.percentile(a, 1), np.percentile(a, 99.5)
        a = np.clip((a - lo) / max(hi - lo, 1), 0, 1); IMG[k] = (Image.fromarray((a[..., None] * np.array([236, 230, 214], np.float32)).astype(np.uint8)), s)
    return IMG[k]

# Natural-Earth maps (mshorts VMap): (lon centre, lat centre, degrees wide)
V_GULF, V_SIRTE, V_AFRICA = (16.8, 31.9, 8.5), (16.55, 31.2, 0.45), (17.0, 3.0, 78.0)

# ------------------------------------------------------------------ shot constructors
CROP = {}
ILL = ""
TB = {}
def DT(rid):
    return ""
def KB(rid, crop=None, z=(1.03, 1.13), c0=(0.5, 0.5), c1=None, tag=None, dim=0.0): return ("kb", dict(rid=rid, crop=crop or CROP.get(rid), z=z, c0=c0, c1=c1 or c0, tag=tag or TB.get(rid), dim=dim))
def KBP(rid, crop=None, h=880, rot=-1.5, tag=None, x=0.5): return ("kbp", dict(rid=rid, crop=crop or CROP.get(rid), h=h, rot=rot, tag=tag or DT(rid), x=x))
def TCARD(big, sub, bg): return ("tcard", dict(big=big, sub=sub, bg=bg))
def NMAP(view, ops=(), z=(1.0, 1.06), c0=(0.5, 0.5), c1=None): return ("nmap", dict(view=view, ops=list(ops), z=z, c0=c0, c1=c1 or c0))
def TOON(rid, num=None, sub=None, red=False): return ("toon", dict(rid=rid, num=num, sub=sub, red=red))
def COUNTER(steps, sub, bg, red=False, size=420): return ("counter", dict(steps=steps, sub=sub, bg=bg, red=red, size=size))
def DOC(rid, marks, zoom=1.0, tag=None): return ("doc", dict(rid=rid, marks=marks, zoom=zoom, tag=tag or DT(rid)))
CROPV = {}
LIFT = {'E3': 0.7, 'E23': 0.75, 'E21': 0.75, 'E31': 0.75}                     # gamma: below 1 lifts the dark clips (LESSONS 34)
def VID(rid, at=0.0, speed=1.0, look="grade", z=(1.0, 1.06), c=(0.5, 0.5), crop=None, tag=None, dim=0.0):
    return ("vid", dict(rid=rid, at=at, speed=speed, look=look, z=z, c=c, crop=crop or CROPV.get(rid), tag=tag or TB.get(rid), dim=dim, lift=LIFT.get(rid)))
def GHOST(bg, fg, crop, z=(1.0, 1.08), tag=None): return ("ghost", dict(bg=bg, fg=fg, crop=crop, z=z, tag=tag))
def VIDP(rid, at=0.0, speed=1.0, h=560, bg="C10", tag=None): return ("vidp", dict(rid=rid, at=at, speed=speed, h=h, bg=bg, tag=tag or TB.get(rid)))

EMERY, RICHMOND, DALLAS, BURBANK2, HKG = (-122.29, 37.83), (-122.38, 37.92), (-96.8, 32.78), (-118.31, 34.18), (114.04, 22.31)
V_BAY, V_US2 = (-122.3, 37.8, 1.6), (-100.0, 37.5, 58.0)
def HOST(expr, name=None): return ("host", dict(expr=expr, name=name))
SHOTS = [
 # COLD OPEN (0-9): IPO day
 (0, VID("E15", at=1.0)),
 ((0, "salaries|pocket"), VID("E17", at=0.5)),
 (1, TCARD("1995", "Wednesday, 29 November  ·  the Nasdaq", "E13")),
 (2, VID("E11", at=2.0)),
 (3, COUNTER([((3, "twenty"), "$22")], "PIXAR'S IPO PRICE  ·  NASDAQ: PIXR", "E13", size=380)),
 (4, COUNTER([((4, "forty"), "$49.50"), ((4, "thirty"), "$39"), ((4, "seventy"), "+77%")], "FIRST DAY  ·  29 NOV 1995", "E12", size=300)),
 (5, VID("E19", at=1.0)),
 (6, KB("B1", z=(1.03, 1.12), c0=(0.5, 0.3))),
 (7, TOON("T3")),
 (8, KB("C10", z=(1.03, 1.12))),
 (9, HOST("wave", ("NOAH", "THE FILE KEEPER"))),
 # 1986: THE $10M DEAL (10-20)
 (10, VID("E30", at=1.0)),
 (11, TCARD("1986", "Monday, 3 February  ·  Northern California", "C14")),
 (12, KB("B1", z=(1.06, 1.16), c0=(0.5, 0.25))),
 (13, VID("E31", at=1.0)),
 (14, VID("E1", at=1.0)),
 (15, KB("B12", z=(1.03, 1.12))),
 ((15, "star|wars"), KB("C13", z=(1.03, 1.12))),
 (16, COUNTER([((16, "five"), "$5M"), ((16, "cash"), "+ $5M")], "TO LUCASFILM  ·  INTO THE NEW COMPANY", "E20", size=300)),
 (17, COUNTER([((17, "ten"), "$10,000,000"), ((17, "seventy"), "JOBS: 70%")], "FEBRUARY 1986", "E19", size=220)),
 (18, HOST("smirk")),
 (19, KB("B9", z=(1.03, 1.12))),
 ((19, "catmull|cat"), KB("B7", z=(1.03, 1.12))),
 (20, VID("E16", at=1.0)),
 # WHO THEY WERE (21-32)
 (21, KB("B8", z=(1.03, 1.12))),
 (22, KB("B12", z=(1.06, 1.16), c0=(0.5, 0.35))),
 ((22, "catmull|cat"), KB("B6", z=(1.03, 1.12))),
 (23, KB("B10", z=(1.03, 1.12))),
 (24, KB("C11", z=(1.03, 1.12))),
 (25, KB("B21", z=(1.03, 1.12))),
 (26, VID("E32", at=1.0)),
 (27, VID("E24", at=1.0)),
 (28, KB("B21", z=(1.06, 1.16), c0=(0.5, 0.35), dim=0.15)),
 (29, KB("C14", z=(1.03, 1.12))),
 (30, KB("B4", z=(1.03, 1.12))),
 (31, KB("C13", z=(1.05, 1.15))),
 (32, KB("C10", z=(1.05, 1.15), c0=(0.5, 0.4))),
 # THE HARDWARE FLOP (33-49)
 (33, VID("E2", at=1.0)),
 (34, KB("C7", z=(1.03, 1.12))),
 (35, COUNTER([((35, "hundred"), "$135,000")], "ONE PIXAR IMAGE COMPUTER", "C10", size=300)),
 (36, VID("E4", at=1.0)),
 (37, HOST("laugh")),
 (38, COUNTER([((38, "few"), "A FEW HUNDRED")], "SOLD BY 1990, AT MOST", "E3", size=240, red=True)),
 (39, VID("E23", at=1.0)),
 (40, COUNTER([((40, "forty"), "42")], "EMPLOYEES LEFT, 1991", "E23", size=420, red=True)),
 (41, KB("B5", z=(1.03, 1.12))),
 (42, VID("E18", at=1.0)),
 (43, VID("E17", at=2.0)),
 (44, KB("B11", z=(1.03, 1.12))),
 (45, COUNTER([((45, "fifty"), "~$50,000,000")], "JOBS' OWN MONEY, ALL IN", "E19", size=240, red=True)),
 (46, VID("E13", at=2.0)),
 (47, VID("E15", at=3.0)),
 (48, VID("E22", at=1.0)),
 (49, HOST("think")),
 # LUXO JR. (50-64)
 (50, VID("E21", at=1.0)),
 (51, TOON("T1")),
 (52, TCARD("1986", "Sunday, 17 August  ·  SIGGRAPH, Dallas", "E3")),
 (53, VID("E26", at=1.0)),
 (54, TOON("T1")),
 (56, VID("E28", at=1.0)),
 (57, KB("B21", z=(1.03, 1.12))),
 (58, HOST("shock")),
 (59, KB("B13", z=(1.03, 1.12))),
 (60, TOON("T1", num="OSCAR NOM", sub="FIRST FULLY CG FILM NOMINATED")),
 (61, TOON("T2", num="OSCAR WIN", sub="MARCH 1989")),
 (62, VID("E25", at=1.0)),
 (63, VID("E6", at=1.0)),
 (64, VID("E5", at=1.0)),
 # DISNEY DEAL + TOY STORY (65-85)
 (65, KB("C1", z=(1.03, 1.12))),
 (66, COUNTER([((66, "twenty"), "~$26M")], "DISNEY FUNDS 3 PIXAR FILMS  ·  1991", "C1", size=300)),
 (67, TOON("T3")),
 (68, KB("B14", z=(1.03, 1.12))),
 (69, HOST("smirk")),
 (70, TOON("T5")),
 (71, TOON("T3", num="NOV 1993", sub="DISNEY STOPS PRODUCTION", red=True)),
 (72, VID("E23", at=2.0)),
 (73, TOON("T5")),
 (74, VID("E6", at=3.0)),
 (75, COUNTER([((75, "hundred"), "114,000")], "FRAMES", "E4", size=360)),
 (76, COUNTER([((76, "eight"), "800,000")], "MACHINE-HOURS OF RENDERING", "E6", size=320)),
 (77, COUNTER([((77, "seven"), "~7 HOURS")], "OF COMPUTER TIME PER FRAME", "E5", size=300)),
 (78, TOON("T3")),
 (79, VID("E29", at=1.0)),
 (80, TOON("T3", num="$30M", sub="THE BUDGET")),
 (81, TCARD("1995", "Wednesday, 22 November  ·  Toy Story opens", "E3")),
 (82, TOON("T3", num="$29M", sub="FIRST WEEKEND")),
 (83, TOON("T5", num="$370M", sub="WORLDWIDE, FIRST RUN  ·  NO. 1 IN THE US")),
 (84, KB("B13", z=(1.03, 1.12))),
 (85, HOST("smirk")),
 # IPO (86-94)
 (86, VID("E11", at=4.0)),
 (87, VID("E12", at=2.0)),
 (88, COUNTER([((88, "twenty"), "$22"), ((88, "forty"), "$49.50"), ((88, "thirty"), "$39")], "29 NOV 1995", "E13", size=320)),
 (89, COUNTER([((89, "hundred"), "$132M")], "RAISED", "E20", size=380)),
 (90, KB("B5", z=(1.05, 1.15))),
 (91, COUNTER([((91, "twelve"), "~$12")], "A FEW WEEKS LATER", "E13", size=380, red=True)),
 (92, HOST("smirk")),
 (93, KB("B4", z=(1.03, 1.12))),
 (94, KB("B2", z=(1.03, 1.12))),
 # THE STREAK (95-106)
 (95, KB("C1", z=(1.05, 1.15))),
 (96, TCARD("1997", "a new Disney deal  ·  50/50", "C1")),
 (97, KB("B15", z=(1.03, 1.12))),
 (98, VID("E20", at=1.0)),
 (99, HOST("think")),
 (100, TOON("T4", num="$360M", sub="A BUG'S LIFE  ·  1998")),
 (101, TOON("T5", num="$500M+", sub="TOY STORY 2  ·  1999")),
 (102, TOON("T6", num="$500M+", sub="MONSTERS, INC.  ·  2001")),
 (103, TOON("T7", num="$870M", sub="FINDING NEMO  ·  2003")),
 (104, TOON("T8", num="$600M+", sub="THE INCREDIBLES  ·  2004")),
 ((104, "brad|bird"), KB("B17", z=(1.03, 1.12))),
 (105, COUNTER([((105, "five"), "5 FOR 5")], "HITS  ·  NO MISSES", "E19", size=340)),
 (106, KB("C1", z=(1.06, 1.16), c0=(0.5, 0.4))),
 # EISNER (107-116)
 (107, KB("B15", z=(1.05, 1.15), c0=(0.5, 0.3))),
 (108, VID("E14", at=1.0)),
 (109, VID("E24", at=2.0)),
 (110, TCARD("2004", "Thursday, 29 January", "E3")),
 (111, KB("B5", z=(1.06, 1.16), dim=0.1)),
 (112, TOON("T9")),
 (113, HOST("think")),
 (114, KB("B14", z=(1.03, 1.12), dim=0.1)),
 (115, KB("B16", z=(1.03, 1.12))),
 (116, ("midask", dict(bg="T7", ln=116))),
 # IGER (117-124)
 (117, KB("B16", z=(1.06, 1.16), c0=(0.5, 0.3))),
 (118, NMAP((114.0, 22.4, 3.0), ops=[("pin", *HKG, "HONG KONG DISNEYLAND", 0.3)])),
 (119, TOON("T6")),
 (120, VID("E3", at=2.0)),
 (121, KB("B4", z=(1.03, 1.12))),
 (122, KB("B2", z=(1.05, 1.15))),
 (123, HOST("smirk")),
 (124, KB("B16", z=(1.03, 1.12))),
 # THE SALE (125-139)
 (125, TCARD("2006", "Tuesday, 24 January  ·  the announcement", "C1")),
 (126, COUNTER([((126, "two"), "2.3")], "DISNEY SHARES FOR EVERY PIXAR SHARE", "E20", size=380)),
 (127, COUNTER([((127, "seven"), "$7,400,000,000")], "DISNEY BUYS PIXAR", "E19", size=200)),
 (128, KB("B8", z=(1.03, 1.12))),
 (129, KB("B4", z=(1.05, 1.15))),
 (130, KB("B3", z=(1.03, 1.12))),
 (131, TOON("T9", num="CARS", sub="JUNE 2006  ·  ALREADY DISNEY")),
 (132, HOST("laugh")),
 (133, COUNTER([((133, "three"), "3")], "DISNEY SHARES JOBS OWNED BEFORE THE DEAL", "E14", size=520)),
 (134, COUNTER([((134, "hundred"), "138,000,007")], "AFTER THE DEAL  ·  SEC FILING, MAY 2006", "E19", size=220)),
 (135, KB("B2", z=(1.05, 1.15))),
 (136, COUNTER([((136, "ten"), "$10M"), ((136, "seven"), "$7.4B"), ((136, "hundred"), "x740")], "1986  →  2006", "E20", size=300)),
 (137, KB("C1", z=(1.03, 1.12))),
 (138, VID("E22", at=2.0)),
 (139, HOST("smirk")),
 # GOLDEN RUN, CHANGE (140-152)
 (140, TOON("T10")),
 ((141, "wall"), TOON("T11")),
 ((141, "up"), TOON("T12")),
 (142, TOON("T13", num="$1 BILLION+", sub="TOY STORY 3  ·  THE FIRST ANIMATED FILM PAST $1B")),
 (143, COUNTER([((143, "eight"), "$800M+"), ((143, "one|point"), "$1.2B+")], "COCO  ·  INCREDIBLES 2", "E19", size=280)),
 (144, TOON("T6")),
 (145, KB("B8", z=(1.05, 1.15))),
 (146, COUNTER([((146, "billion"), "$1 BILLION+")], "FROZEN  ·  DISNEY ANIMATION, 2013", "E20", size=280)),
 (147, HOST("smirk")),
 (148, KB("B2", z=(1.03, 1.12), dim=0.15)),
 (149, VID("E21", at=2.0)),
 (150, TOON("T14", num="FLOP", sub="THE GOOD DINOSAUR  ·  2015", red=True)),
 (151, KB("B21", z=(1.03, 1.12), dim=0.1)),
 (152, KB("B20", z=(1.03, 1.12))),
 # COVID + SLUMP (153-161)
 (153, TCARD("2020", "Covid", "E3")),
 (154, TOON("T15", num="MARCH 2020", sub="THEATERS CLOSE DAYS LATER", red=True)),
 (155, TOON("T16")),
 ((155, "luca"), TOON("T17")),
 (156, VID("E3", at=4.0)),
 (157, HOST("think")),
 (158, TOON("T18", num="$226M", sub="LIGHTYEAR  ·  ON A $200M BUDGET", red=True)),
 (159, COUNTER([((159, "five"), "~$500M")], "ELEMENTAL  ·  2023", "E19", size=320)),
 (160, COUNTER([((160, "seven"), "$1.7 BILLION")], "INSIDE OUT 2  ·  PIXAR'S BIGGEST", "E20", size=260)),
 (161, COUNTER([((161, "hundred"), "~175")], "LAYOFFS  ·  MAY 2024", "E23", size=360, red=True)),
 # ELIO (162-170)
 (162, TOON("T19")),
 (163, TCARD("2025", "Friday, 20 June", "E3")),
 (164, TOON("T19", num="$20.8M", sub="FIRST US WEEKEND", red=True)),
 (165, COUNTER([((165, "worst"), "WORST OPENING")], "IN PIXAR HISTORY", "E3", size=260, red=True)),
 (166, VID("E26", at=2.0)),
 (167, VID("E28", at=2.0)),
 (168, HOST("disappointed")),
 (169, TOON("T19", num="$154M", sub="WORLDWIDE", red=True)),
 (170, VID("E3", at=6.0)),
 # 2026 (171-177)
 (171, TCARD("2026", "this year", "E19")),
 (172, TOON("T20", num="$390M", sub="HOPPERS  ·  NO. 1 OPENING")),
 (173, TOON("T20")),
 (174, COUNTER([((174, "five|toy"), "TOY STORY 5")], "JUNE 2026", "E19", size=280)),
 (175, COUNTER([((175, "hundred"), "$160M")], "TOY STORY 5  ·  FIRST US WEEKEND", "E19", size=320)),
 (176, COUNTER([((176, "billion"), "$1.15 BILLION")], "TOY STORY 5  ·  PIXAR'S 3RD BIGGEST", "E20", size=260)),
 (177, HOST("smirk")),
 # CLOSE (178-183) + END
 (178, KB("C1", z=(1.03, 1.12))),
 (179, COUNTER([((179, "ten"), "$10M"), ((179, "hundred"), "$135,000"), ((179, "fifty"), "$50M")], "THE NUMBERS", "E19", size=260)),
 (180, COUNTER([((180, "twenty"), "$22"), ((180, "seven"), "$7.4B"), ((180, "three"), "3 → 138M")], "THE NUMBERS", "E20", size=260)),
 (181, KB("B1", z=(1.03, 1.12), c0=(0.5, 0.3))),
 (182, TOON("T3")),
 (183, HOST("smirk")),
 ((ENDL, -0.7), ("end", {})),
]
POPS = [((20, "door"), 1.4, "laugh"), ((45, "hundred"), 1.4, "shock"), ((77, "every"), 1.4, "shock"), ((91, "twelve"), 1.4, "disappointed"),
        ((134, "seven"), 1.5, "shock"), ((165, "worst"), 1.4, "shock"), ((176, "billion"), 1.4, "laugh")]
SHOTS.sort(key=lambda s: KT(s[0]))
SHOT_T = [KT(s[0]) for s in SHOTS]; SHOT_T[0] = 0.0          # the cold open owns frame 1

OV = [
 (0, -0.8, "hookleft", ("$10 MILLION IN.", "LOSSES FOR YEARS.")),
 (6, "jobs", "nameplate", ("STEVE JOBS", "PUSHED OUT OF APPLE, 1985")),
 (19, "smith", "nameplate", ("ALVY RAY SMITH", "PIXAR CO-FOUNDER")),
 (19, "catmull|cat", "nameplate", ("ED CATMULL", "PIXAR CO-FOUNDER")),
 (25, "lasseter", "nameplate", ("JOHN LASSETER", "ANIMATOR, LET GO BY DISNEY")),
 (27, "faster|cheaper", "list", ("FASTER?", "CHEAPER?", "NEITHER.")),
 (36, "hospitals", "list", ("HOSPITALS", "GOVERNMENT", "INTELLIGENCE AGENCIES")),
 (37, "hollywood", "typecenter_red", "NOT HOLLYWOOD."),
 (58, "mother|father", "quote", ("“John, was the parent lamp" + chr(10) + "a mother or a father?”", "JIM BLINN, SIGGRAPH 1986")),
 (63, "terminator", "list", ("TERMINATOR 2", "JURASSIC PARK")),
 (69, "katzenberg", "typecenter", "REMEMBER KATZENBERG?"),
 (104, "bird", "nameplate", ("BRAD BIRD", "DIRECTOR, THE INCREDIBLES")),
 (107, "eisner", "nameplate", ("MICHAEL EISNER", "DISNEY CEO")),
 (111, "moving", "quote", ("“After ten months of trying to strike a deal" + chr(10) + "with Disney, we're moving on.”", "STEVE JOBS, 29 JAN 2004")),
 (115, "iger", "nameplate", ("BOB IGER", "DISNEY CEO FROM 1 OCT 2005")),
 (152, "docter", "nameplate", ("PETE DOCTER", "DIRECTOR, UP AND INSIDE OUT")),
 (167, "complaining", "quote", ("“Stop complaining that Disney doesn't make original" + chr(10) + "stories if you don't show up to movie theaters.”", "A CREATOR'S LINE, POSTED BY @PIXAR, JUNE 2025")),
]

def OT(ln, off): return T[ln] + off if isinstance(off, (int, float)) else (wt(ln, off) or T[ln] + 0.3)

# ------------------------------------------------------------------ drawing helpers
def shot_at(t):
    k = 0
    for j, st in enumerate(SHOT_T):
        if st <= t: k = j
    t0 = SHOT_T[k]; t1 = SHOT_T[k + 1] if k + 1 < len(SHOTS) else DUR
    return k, SHOTS[k], t0, t1

def view(src, cx, cy, s):
    w, h = W / s, H / s; box = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
    if box[0] >= 0 and box[1] >= 0 and box[2] <= src.width and box[3] <= src.height:
        return src.resize((W, H), Image.BICUBIC, box=box).convert("RGBA")
    c = Image.new("RGB", (W, H), INK)
    ix0, iy0, ix1, iy1 = max(box[0], 0), max(box[1], 0), min(box[2], src.width), min(box[3], src.height)
    if ix1 > ix0 and iy1 > iy0:
        part = src.resize((max(1, int((ix1 - ix0) * s)), max(1, int((iy1 - iy0) * s))), Image.BICUBIC, box=(ix0, iy0, ix1, iy1))
        c.paste(part, (int((ix0 - box[0]) * s), int((iy0 - box[1]) * s)))
    return c.convert("RGBA")

def spotlight(c, box, k):
    if k <= 0: return
    m = Image.new("L", (W, H), 255); ImageDraw.Draw(m).rectangle([int(v) for v in box], fill=0); m = m.filter(ImageFilter.GaussianBlur(10))
    lay = Image.new("RGBA", (W, H), (8, 8, 9, 0)); lay.putalpha(m.point(lambda v: int(v * 0.62 * k))); c.alpha_composite(lay)

def lower(c, s, t, t0):
    if t < t0: return
    lay = Image.new("RGBA", (W, 260), (0, 0, 0, 0)); g = np.clip(np.linspace(0, 1, 260) * 1.7, 0, 1)[:, None] ** 1.3 * 238
    lay.putalpha(Image.fromarray(np.repeat(g, W, 1).astype(np.uint8))); c.alpha_composite(lay, (0, H - 260))
    L.typewriter(c, s, t, t0, 90, H - 110, size=38, cps=34, cursor=False)
    L.rule(c, 90, 90 + min(len(s), 40) * 23, H - 76, t, t0 + 0.2, width=5)
def under(c, s, t, t0):
    if t < t0: return
    lay = Image.new("RGBA", (W, 104), (0, 0, 0, 0)); ImageDraw.Draw(lay).rectangle((0, 0, W, 104), fill=(0, 0, 0, 190))
    c.alpha_composite(lay, (0, 796)); L.typewriter(c, s, t, t0, W / 2, 848, size=46 if len(s) < 48 else 38, cps=30, anchor="mm", cursor=False)

SLOT = {"hookleft": "center", "lower": "bottom", "under": "bottom", "nameplate": "bottom", "typecenter": "center", "typecenter_red": "center", "list": "center", "quote": "center", "listL": "center", "quoteL": "center", "quoteR": "center"}
OVT = [OT(ln, off) for ln, off, _, _ in OV]
def ov_end(j, shot_t1):
    sl = SLOT.get(OV[j][2])
    if not sl: return shot_t1
    end = shot_t1                                  # the EARLIEST later overlay in the slot wins, whatever its list order
    for j2 in range(len(OV)):
        if OVT[j2] <= OVT[j] or j2 == j: continue
        k2 = OV[j2][2]
        if SLOT.get(k2) == sl or (sl == "bottom" and k2 in ("list", "typecenter", "typecenter_red", "quote", "listL", "quoteL", "quoteR")):
            end = min(end, OVT[j2] - 0.05)
    return end
NO_BOTTOM = False                                  # teasers: their own captions replace the bottom band
def draw_ov(c, t, shot_t0, shot_t1):
    for j, (ln, off, kind, a) in enumerate(OV):
        t0 = OVT[j]
        if kind == "badge": continue                                   # badges run across shots (draw_badge)
        if kind == "subpop":                                           # the case tab runs its full length across shot cuts
            if t0 <= t < t0 + BA.PILL_LEN: ov_extra(c, kind, a, t, t0)
            continue
        if kind == "brand":                                            # so does the stamp
            if t0 <= t < t0 + BA.STAMP_LEN: ov_extra(c, kind, a, t, t0)
            continue
        if t < t0 or t >= shot_t1 or t0 < shot_t0 - 0.2: continue
        if NO_BOTTOM and SLOT.get(kind) == "bottom": continue
        if t >= ov_end(j, shot_t1): continue
        if kind == "lower": lower(c, a, t, t0)
        elif kind == "under": under(c, a, t, t0)
        elif kind in ("typecenter", "typecenter_red"):
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(lay).rectangle((0, H / 2 - 110, W, H / 2 + 110), fill=(0, 0, 0, 185)); c.alpha_composite(lay)
            if t0 <= 0.05:                                             # frame 1: the hook text is already there (LESSONS 1)
                L.text(c, a, W / 2, H / 2, 96 if len(a) < 26 else 74, RED if kind.endswith("red") else BONE, TYPE)
            else:
                L.typewriter(c, a, t, t0, W / 2, H / 2, size=96 if len(a) < 26 else 74, fill=RED if kind.endswith("red") else BONE, cps=16, anchor="mm", cursor=False)
        elif kind in ("list", "listL"):
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 150)); c.alpha_composite(lay); sz = 74 if max(len(s) for s in a) < 24 else 58
            if kind == "listL": sz = min(sz, 52)
            for i, s in enumerate(a):
                L.typewriter(c, s, t, t0 + i * 0.8, W * (0.29 if kind == "listL" else 0.5), H / 2 - (len(a) - 1) * 60 + i * 120, size=sz, cps=20, anchor="mm", cursor=False)
        elif kind == "stamp": L.stamp(c, a[0], a[1], a[2], t, t0, size=100)
        elif kind in ("quote", "quoteL", "quoteR"):
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 160)); c.alpha_composite(lay); qs = a[0].split("\n"); qx = W * {"quoteL": 0.30, "quoteR": 0.74}.get(kind, 0.5)
            for i, q in enumerate(qs):
                L.text(c, q, qx, H / 2 - 40 - (len(qs) - 1) * 42 + i * 84, 44 if kind in ("quoteL", "quoteR") else (50 if NO_BOTTOM and len(q) > 44 else 60), BONE, SER, alpha=ease((t - t0 - 0.25 * i) / 0.4))
            L.typewriter(c, a[1], t, t0 + 0.6, qx, H / 2 + 60 + (len(qs) - 1) * 42, size=34, fill=STEEL, cps=34, anchor="mm", cursor=False)
        else: ov_extra(c, kind, a, t, t0)

BADGES = sorted((OVT[j], OV[j][3]) for j in range(len(OV)) if OV[j][2] == "badge")
def draw_badge(c, t):
    """the clock, top-left: shows for 9 s from its line (or until the next one), across shot cuts"""
    cur = None
    for k, (tm, s) in enumerate(BADGES):
        if t >= tm: cur = (tm, s, BADGES[k + 1][0] if k + 1 < len(BADGES) else 1e9)
    if not cur: return
    tm, s, nxt = cur; end = min(tm + 9.0, nxt)
    if t >= end: return
    al = ease((t - tm) / 0.2) * ease((end - t) / 0.4); f = L.font(TYPE, 40); w = f.getlength(s)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(lay)
    dd.rectangle((36, 34, 36 + w + 46, 98), fill=(0, 0, 0, int(205 * al))); dd.rectangle((36, 34, 45, 98), fill=RED + (int(255 * al),))
    dd.text((66, 66), s, font=f, fill=BONE + (int(255 * al),), anchor="lm"); c.alpha_composite(lay)

PC = {}
def pcard(rid, crop, w, rot):
    k = (rid, crop, w, rot)
    if k not in PC: PC[k] = L.print_card(tone(rid, crop), w, rot=rot)
    return PC[k]
def pcard_h(rid, crop, h, rot):
    src = tone(rid, crop); return pcard(rid, crop, int(h * src.width / src.height), rot)
BG = {}
def blur_bg(rid, crop):
    k = (rid, crop)
    if k not in BG:
        src = tone(rid, crop); s = max(W / src.width, H / src.height)
        im = src.resize((int(src.width * s) + 1, int(src.height * s) + 1), Image.BICUBIC); x0, y0 = (im.width - W) // 2, (im.height - H) // 2
        im = im.crop((x0, y0, x0 + W, y0 + H)).filter(ImageFilter.GaussianBlur(30))
        BG[k] = Image.blend(im, Image.new("RGB", (W, H), INK), 0.62).convert("RGBA")
    return BG[k]

def tag(c, s):
    return                                                     # no on-screen source tags (Omar vibe; credits in the description)
    if not s: return
    f = L.font(TYPE, 24); w = f.getlength(s)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(lay).rectangle((W - 60 - w, 30, W - 30, 72), fill=(0, 0, 0, 150)); c.alpha_composite(lay)
    ImageDraw.Draw(c).text((W - 45, 51), s, font=f, fill=STEEL, anchor="rm")

def ov_extra(c, kind, a, t, t0):
    if kind == "nameplate":
        lay = Image.new("RGBA", (W, 420), (0, 0, 0, 0)); g = np.clip(np.linspace(0, 1, 420) * 1.6, 0, 1)[:, None] ** 1.2 * 240
        lay.putalpha(Image.fromarray(np.repeat(g, W, 1).astype(np.uint8))); c.alpha_composite(lay, (0, H - 420))
        L.typewriter(c, a[0], t, t0, 90, 772, size=90, fill=BONE, cps=18, anchor="lm", fnt=COND, cursor=False)
        L.rule(c, 92, 92 + len(a[0]) * 41, 824, t, t0 + 0.4, width=6)
        L.typewriter(c, a[1], t, t0 + 0.6, 92, 866, size=30, fill=STEEL, cps=40, anchor="lm", cursor=False)
    elif kind == "brand":                                      # the animated File Keeper stamp (band sweep, mark, letters, file line)
        if t - t0 < BA.STAMP_LEN: c.alpha_composite(BA.stamp_frame(t - t0, BP.LABEL["px30"]))
    elif kind == "hookleft":                                   # frame-1 hook text in thumbnail blocks, left, off the face
        f = L.font(COND, 132); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for i, s in enumerate(a):
            y = H / 2 - 130 + i * 180; w = f.getlength(s)
            d.rectangle((80, y - 82, 80 + w + 56, y + 82), fill=((0, 0, 0, 230) if i == 0 else (255, 204, 0, 255)))
            d.text((108, y), s, font=f, fill=(BONE + (255,)) if i == 0 else (10, 10, 10, 255), anchor="lm")
        c.alpha_composite(lay)
    elif kind == "subpop":                                     # the File Keeper case tab (no ask: the spoken mid ask does that)
        if t - t0 < BA.PILL_LEN: c.alpha_composite(BA.chip_frame(t - t0, BP.LABEL["px30"]), (0, BP.PILL_Y))

def doc_frame(a, t, t0, t1):
    """a Board / log page, paper-toned; the camera follows each spoken line, which gets a spotlight and a red underline"""
    rid = a["rid"]; src, k = page_img(rid); rows = ocr(rid); mk = []
    for q, key in a["marks"]:
        b = ob(rid, q)
        if b: mk.append((tuple(v * k for v in b), AT(key)))
    if rows:
        bx0 = np.percentile([r["box"][0] for r in rows], 10) * k; bx1 = np.percentile([r["box"][2] for r in rows], 90) * k
    else: bx0, bx1 = 0.08 * src.width, 0.92 * src.width
    u = clamp01((t - t0) / max(t1 - t0, 1e-6))
    s = W * 0.84 / max(bx1 - bx0, 1) * a.get("zoom", 1.0) * (1.0 + 0.05 * u)
    cx = (bx0 + bx1) / 2; cy = (mk[0][0][1] + mk[0][0][3]) / 2 if mk else src.height * 0.4; act = None
    for b, tm in mk:
        cy += ((b[1] + b[3]) / 2 - cy) * ease((t - tm + 0.15) / 0.6)
        if t >= tm: act = (b, tm)
    cx = min(max(cx, W / 2 / s), src.width - W / 2 / s) if src.width * s > W else src.width / 2
    cy = min(max(cy, H / 2 / s), src.height - H / 2 / s) if src.height * s > H else src.height / 2
    c = view(src, cx, cy, s)
    if act:
        b, tm = act; sx0, sy0, sx1, sy1 = (b[0] - cx) * s + W / 2 - 18, (b[1] - cy) * s + H / 2 - 12, (b[2] - cx) * s + W / 2 + 18, (b[3] - cy) * s + H / 2 + 12
        spotlight(c, (sx0, sy0, sx1, sy1), ease((t - tm) / 0.35))
        uu = ease((t - tm - 0.1) / 0.3); ImageDraw.Draw(c).rectangle((sx0 + 10, sy1 + 4, sx0 + 10 + (sx1 - sx0 - 20) * uu, sy1 + 11), fill=RED)
    c = L.vignette(c, 0.45); tag(c, a.get("tag") or DT.get(rid)); return c

_TOONC = {}
def toon_frame(a, t, t0, t1):
    rid = a["rid"]
    ck = (rid, bool(a["num"]))
    if ck not in _TOONC:
        src = Image.open(P(rid)).convert("RGBA"); rgb = src.convert("RGB")
        s_ = max(W / rgb.width, H / rgb.height) * 1.15; bg = rgb.resize((int(rgb.width * s_), int(rgb.height * s_)), Image.BICUBIC)
        bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H)).filter(ImageFilter.GaussianBlur(28))
        bg = ImageEnhance.Brightness(ImageEnhance.Color(bg).enhance(1.6)).enhance(0.45).convert("RGBA")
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
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); f = L.font("F:/thumbkit/fonts/LuckiestGuy-Regular.ttf", 170); fs = L.font("F:/thumbkit/fonts/Montserrat-ExtraBold.ttf", 44)
        while f.getlength(a["num"]) > W * 0.42 and f.size > 90: f = L.font("F:/thumbkit/fonts/LuckiestGuy-Regular.ttf", f.size - 10)
        x = W * 0.76; y = H * 0.42 + (1 - v) * 60
        d.text((x, y), a["num"], font=f, fill=col + (int(255 * v),), anchor="mm", stroke_width=10, stroke_fill=(0, 0, 0, int(255 * v)))
        if a["sub"]: d.text((x, y + 150), a["sub"], font=fs, fill=(255, 255, 255, int(255 * v)), anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0, int(255 * v)))
        c.alpha_composite(lay)
    return c

def counter_frame(a, t, t0, t1):
    c = blur_bg(a["bg"], CROP.get(a["bg"])).copy(); c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 120)))
    cur = None
    for key, s in a["steps"]:
        if t >= AT(key) - 0.05: cur = (s, AT(key))
    if cur:
        s, tm = cur; u = ease((t - tm) / 0.25); f = L.font("F:/thumbkit/fonts/LuckiestGuy-Regular.ttf", int(a.get("size", 420) * 0.85 * (1.15 - 0.15 * u)))
        while f.getlength(s) > W * 0.9 and f.size > 80: f = L.font("F:/thumbkit/fonts/LuckiestGuy-Regular.ttf", f.size - 10)
        ImageDraw.Draw(c).text((W / 2, H / 2 - 60), s, font=f, fill=(RED if a["red"] else BONE), anchor="mm", stroke_width=10, stroke_fill=(0, 0, 0))
    L.typewriter(c, a["sub"], t, t0 + 0.2, W / 2, H / 2 + 230, size=52, fill=STEEL, cps=30, anchor="mm", cursor=False)
    return c

def tcard_frame(a, t, t0, t1):
    bg = a["bg"]; crop = CROP.get(bg)
    c = blur_bg(bg, crop).copy(); card = pcard_h(bg, crop, 560, 3)
    c.alpha_composite(card, (int(W * 0.72 - card.width / 2), int(H / 2 - card.height / 2)))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = np.clip(1.25 - np.linspace(0, 1, W) * 1.9, 0, 1)[None, :] * 235
    lay.putalpha(Image.fromarray(np.repeat(g, H, 0).astype(np.uint8))); c.alpha_composite(lay)
    big = a["big"]; size = 140 if len(big) < 11 else 104
    L.typewriter(c, big, t, t0 + 0.05, 110, H / 2 - 60, size=size, cps=12, anchor="lm", cursor=False)
    L.text(c, a["sub"], 115, H / 2 + 60, 50, BONE, SER, anchor="lm", alpha=ease((t - t0 - 0.9) / 0.4))
    L.rule(c, 115, 760, H / 2 + 110, t, t0 + 1.1)
    return c


# ------------------------------------------------------------------ burned-in captions (word-synced; the current word in yellow)
CAPFIX = {'Cat-mull': 'Catmull', 'Catmull,': 'Catmull,', 'Sig-graph': 'SIGGRAPH', 'Siggraph': 'SIGGRAPH', 'Render Man': 'RenderMan', 'Eye-ger': 'Iger', 'Eyeger': 'Iger', 'Ellio': 'Elio', 'LEO': 'Elio', 'Elio,': 'Elio,', 'Elliot': 'Elio', 'Rat-a-too-ee': 'Ratatouille', 'Lux-oh': 'Luxo', 'Wall-E': 'WALL-E', 'Wally': 'WALL-E', 'Lassiter': 'Lasseter', 'Pixel': 'Pixar', 'Ample.': 'Apple.', 'Ample': 'Apple', 'Eiger': 'Iger', 'Aiger': 'Iger', 'Eiger,': 'Iger,', (102, 'inking'): 'Inc.,', (141, 'Wall'): 'WALL-E,', (141, 'E,'): ''}
def capfix(i, w):
    m = re.match(r"^(.*?)([.,?!;:]*)$", w); core, pun = m.group(1), m.group(2)
    if (i, w) in CAPFIX: return CAPFIX[(i, w)]
    if (i, core) in CAPFIX: r = CAPFIX[(i, core)]; return r + pun if r else ""
    if core in CAPFIX: return CAPFIX[core] + pun
    return w
CAP_Y, CAP_F = 996, None
CAPSTYLE = os.environ.get("LH_CAPSTYLE", "A")          # owner 29 Nov: A chosen (Montserrat ExtraBold, yellow spoken word)
def _caps():
    out = []
    for i in range(len(LINES)):
        ws = [(T[i] + rel, capfix(i, w.strip())) for rel, w in WORDS.get(i, []) if w.strip()]
        ws = [(tm, w) for tm, w in ws if w]; mg = []
        for tm, w in ws:                                                              # "al" + "-Bakr" -> "al-Bakr"
            if mg and (w.startswith("-") or mg[-1][1].endswith("-")): mg[-1] = (mg[-1][0], mg[-1][1].rstrip("-") + "-" + w.lstrip("-"))
            elif mg and len(w) > 1 and w[0] in ".," and w[1].isalnum():                     # "8" + ".30" -> "8:30", "a" + ".m." -> "a.m.", "9" + ",998"
                mg[-1] = (mg[-1][0], re.sub(r"^(\d{1,2})\.(\d\d)", r"\1:\2", mg[-1][1] + w))
            else: mg.append((tm, w))
        ws = mg
        ch = []
        for k, (tm, w) in enumerate(ws):
            ch.append((tm, w)); txt = " ".join(x for _, x in ch)
            if len(ch) >= 6 or len(txt) >= 30 or w[-1] in ".,?!;:" or k == len(ws) - 1:
                out.append(ch); ch = []
    caps = []
    for j, chk in enumerate(out):
        t0 = chk[0][0] - 0.05; t1 = out[j + 1][0][0] - 0.05 if j + 1 < len(out) else VO_END
        caps.append((t0, min(t1, chk[-1][0] + 2.2), chk))
    return caps
CAPS = _caps() if WORDS else []
def draw_caps(c, t, side=False):
    global CAP_F
    if side: return draw_caps_side(c, t)
    if NO_BOTTOM or not CAPS or t > VO_END + 0.2: return
    cur = None
    for t0, t1, chk in CAPS:
        if t0 <= t < t1: cur = chk; break
    if not cur: return
    st = CAPSTYLE; fp, size, sw = {"A": ("F:/thumbkit/fonts/Montserrat-ExtraBold.ttf", 62, 7), "B": ("F:/thumbkit/fonts/Poppins-ExtraBold.ttf", 62, 6),
                                     "C": ("F:/thumbkit/fonts/LuckiestGuy-Regular.ttf", 66, 8)}[st]
    words = [w for _, w in cur]; f = L.font(fp, size)
    while True:
        sp = f.getlength(" ") + (30 if st == "B" else 0); ws = [f.getlength(w) for w in words]; gaps = [0 if w.endswith("-") else sp for w in words]; tw = sum(ws) + sum(gaps[:-1])
        if tw <= W * 0.84 or f.size <= 44: break
        f = L.font(fp, f.size - 4)
    x0 = W / 2 - tw / 2; y = CAP_Y - 8
    act = None
    for k, (tm, w) in enumerate(cur):
        nxt = cur[k + 1][0] if k + 1 < len(cur) else tm + 0.6
        if tm <= t < nxt: act = k
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); x = x0          # soft drop shadow under everything
    for k, w in enumerate(words): ds.text((x + 4, y + 6), w, font=f, fill=(0, 0, 0, 200), anchor="lm", stroke_width=sw, stroke_fill=(0, 0, 0, 200)); x += ws[k] + gaps[k]
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); x = x0
    for k, w in enumerate(words):
        on = k == act
        if st == "B" and on:
            bb = d.textbbox((x, y), w, font=f, anchor="lm"); d.rounded_rectangle((bb[0] - 22, bb[1] - 16, bb[2] + 22, bb[3] + 18), 18, fill=(60, 200, 95, 255), outline=(0, 0, 0, 255), width=5)
            d.text((x, y), w, font=f, fill=(255, 255, 255, 255), anchor="lm", stroke_width=sw, stroke_fill=(0, 0, 0, 255))
        elif st == "C" and on:
            g = L.font(fp, int(f.size * 1.12)); d.text((x + ws[k] / 2, y - 2), w, font=g, fill=(255, 214, 0, 255), anchor="mm", stroke_width=sw + 1, stroke_fill=(0, 0, 0, 255))
        else:
            d.text((x, y), w, font=f, fill=((255, 214, 0) if on else (255, 255, 255)) + (255,), anchor="lm", stroke_width=sw, stroke_fill=(0, 0, 0, 255))
        x += ws[k] + gaps[k]
    c.alpha_composite(lay)

CAP_SF = None
def draw_caps_side(c, t):
    """host cutaway: the caption sits in the empty space beside Noah (right half), bigger, up to 3 lines"""
    global CAP_SF
    if not CAPS or t > VO_END + 0.2: return
    cur = None
    for t0, t1, chk in CAPS:
        if t0 <= t < t1: cur = chk; break
    if not cur: return
    if CAP_SF is None: CAP_SF = L.font("F:/thumbkit/fonts/Montserrat-ExtraBold.ttf", 70)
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

# ------------------------------------------------------------------ one archive-film finish on every frame (under the text layers)
FILM = os.environ.get("LH_FILM", "0") == "1"
def _film_lut():
    x = np.arange(256) / 255.0; sc = x + 0.22 * (x - 0.5) * (1 - np.abs(2 * x - 1))      # gentle S-curve
    sc = 0.035 + sc * 0.93                                                                # lifted blacks, soft whites (print look)
    r = np.clip(sc + 0.035 * sc ** 2, 0, 1); g = np.clip(sc + 0.008, 0, 1); b = np.clip(sc * 0.92 + 0.05 * (1 - sc), 0, 1)   # warm highs, teal lows
    return [int(v * 255) for v in r] + [int(v * 255) for v in g] + [int(v * 255) for v in b]
_LUT = _film_lut(); _GRAIN = []
def film(c, t):
    if not FILM: return c
    from PIL import ImageEnhance
    im = ImageEnhance.Color(c.convert("RGB")).enhance(0.86).point(_LUT)
    if not _GRAIN:
        rng = np.random.default_rng(7)
        for _ in range(12):                                                               # fine grain, half-res and scaled up so it reads as film
            n = rng.normal(0, 6.5, (H // 2, W // 2)).astype(np.float32)
            _GRAIN.append(np.asarray(Image.fromarray(np.clip(n + 128, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR), np.int16) - 128)
    a = np.asarray(im, np.int16) + _GRAIN[int(t * FPS) % len(_GRAIN)][..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")

def VFILE(rid):
    for f in sorted(glob.glob(M + rid + "_*")):
        if kind_v(f): return f
    return None
def kind_v(f):
    if not os.path.isfile(f): return False
    h = open(f, "rb").read(12); return h[4:8] == b"ftyp" or h[:4] == b"\x1a\x45\xdf\xa3"
CLIPS = {}
def lifted(g):
    if not g: return grade_im
    lut = [int(255 * (i / 255) ** g) for i in range(256)] * 3
    return lambda im: grade_im(im.convert("RGB").point(lut))
def clip_for(a, t0, t1):
    """one ffmpeg reader per shot; readers of other shots are closed (frames come in order inside a segment)"""
    k = (a["rid"], a["at"], round(t0, 3))
    if k not in CLIPS:
        for k2 in list(CLIPS): CLIPS.pop(k2).close()
        f = VFILE(a["rid"]); need = max(t1 - t0, 0.5)
        _, _, ln = VC.probe(f); avail = max(ln - a["at"] - 0.1, 0.5)
        sp = min(a["speed"], max(0.35, avail / need))                        # slow a short clip down to fill its shot (never the voice)
        CLIPS[k] = VC.Clip(f, src_in=a["at"], speed=sp, crop=a.get("crop"), look=a.get("look", "grade"), z0=max(a["z"][0], 1.0),
                           z1=max(a["z"][1], 1.0), c=a["c"], dur=need, grade=lifted(a.get("lift")))
    return CLIPS[k]
GH = {}
def ghost_frame(a, t, t0, t1):
    c = L.vignette(L.kenburns(tone(a["bg"]), t, t0, t1, a["z"][0] + 0.01, a["z"][1], (0.45, 0.5), (0.45, 0.5)))
    if "fg" not in GH:
        m = tone(a["fg"], a["crop"]).convert("RGB"); k = 980 / m.height; m = m.resize((int(m.width * k), 980), Image.LANCZOS)
        yy, xx = np.mgrid[0:m.height, 0:m.width].astype(np.float32)
        al = np.clip(xx / 300, 0, 1) * np.clip((m.height - 1 - yy) / 220, 0, 1) * np.clip(yy / 80, 0, 1) * 0.92
        m = m.convert("RGBA"); m.putalpha(Image.fromarray((al * 255).astype(np.uint8))); GH["fg"] = m
    m = GH["fg"]; u = clamp01((t - t0) / max(t1 - t0, 1e-6)); c.alpha_composite(m, (int(W - m.width + 30 - 20 * u), int(H - m.height + 20)))
    tag(c, a.get("tag")); return c
def vid_frame(a, t, t0, t1):
    c = L.vignette(clip_for(a, t0, t1).at(t - t0)); tag(c, a.get("tag"))
    if a.get("dim"): c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * a["dim"]))))
    return c
def vidp_frame(a, t, t0, t1):
    """a low-resolution clip as a print on the blurred room photo (never blown up full frame)"""
    c = blur_bg(a["bg"], CROP.get(a["bg"])).copy()
    im = clip_for(dict(a, look="grade", z=(1.0, 1.0), c=(0.5, 0.5)), t0, t1).at(t - t0).convert("RGB")
    h = a["h"]; im = im.resize((int(h * 16 / 9), h), Image.BICUBIC); card = L.print_card(im, im.width, rot=-1.2)
    L.drop(c, card, W / 2, H / 2 - 20, t, t0, dur=0.3, dy=30); tag(c, a.get("tag")); return c

_FACE = {}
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
    k, (key, (kind, a)), t0, t1 = shot_at(t)
    if kind == "kb":
        src = tone(a["rid"], a["crop"]); c = L.vignette(L.kenburns(src, t, t0, t1, max(a["z"][0], 1.01), max(a["z"][1], 1.01), *face_aim(src, (a["rid"], a["crop"]), max(a["z"][0], 1.01), max(a["z"][1], 1.01), a["c0"], a["c1"]))); tag(c, a.get("tag"))
        if a.get("dim"): c.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * a["dim"]))))
    elif kind == "kbp":
        c = blur_bg(a["rid"], a["crop"]).copy(); u = ease(clamp01((t - t0) / max(t1 - t0, 1e-6)))
        card = pcard_h(a["rid"], a["crop"], a["h"], a["rot"]); k2 = 1.0 + 0.05 * u
        card = card.resize((int(card.width * k2), int(card.height * k2)), Image.BICUBIC)
        L.drop(c, card, W * a.get("x", 0.5), H / 2 - 20, t, t0, dur=0.3, dy=30); tag(c, a.get("tag"))
    elif kind == "ghost": c = ghost_frame(a, t, t0, t1)
    elif kind == "vid": c = vid_frame(a, t, t0, t1)
    elif kind == "vidp": c = vidp_frame(a, t, t0, t1)
    elif kind == "tcard": c = tcard_frame(a, t, t0, t1)
    elif kind == "nmap": c = MS.map_panel(a, t, t0, t1)
    elif kind == "doc": c = doc_frame(a, t, t0, t1)
    elif kind == "counter": c = counter_frame(a, t, t0, t1)
    elif kind == "toon": c = toon_frame(a, t, t0, t1)
    elif kind == "host": c = HK.cutaway(t, t0, t1, a["expr"], name=a.get("name"))
    elif kind == "midask":                                     # frozen-feel blurred photo + the File Keeper ask, buttons on the words
        ln = a["ln"]; c = blur_bg(a["bg"], CROP.get(a["bg"])).copy(); wk = lambda w: (wt(ln, w) - t0) if wt(ln, w) is not None else None
        BA.mid_overlay(c, t - t0, t1 - t0, wk("like"), wk("subscrib"), wk("comment"))
    elif kind == "end":                                        # Noah end screen (subscribe on the sign-off line)
        wsb = wt(ENDL + 1, "subscrib"); ww = wt(ENDL + 2, "thanks"); c = HK.end_screen(t - t0, sub_at=(wsb - t0) if wsb else None, wave_at=(ww - t0) if ww else None)
    else:
        c = Image.new("RGBA", (W, H), INK + (255,))
    c = film(c, t)
    draw_ov(c, t, t0, t1)
    pass                                                       # no typewriter date badges (Omar vibe)
    if kind not in ("host", "end"):
        for pk, pd, pe in POPS:
            tp = AT(pk) - 0.1; HK.corner(c, t, tp, tp + pd, pe)
    draw_caps(c, t, side=(kind == "host"))
    return c

# ------------------------------------------------------------------ audio
def load(p, sr=48000):
    a, s = sf.read(p, dtype="float32", always_2d=True); a = a.mean(1)
    if s != sr: a = np.interp(np.arange(int(len(a) * sr / s)) / sr, np.arange(len(a)) / s, a).astype(np.float32)
    return a
def tl(i, off=0.0): return T[i] + off
RADIO = set()
def enhance_vo(src):
    out = B + "vo_enh.wav"
    if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(src):
        af = ("aresample=48000:resampler=soxr,highpass=f=70,equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3000:t=q:w=1.5:g=1.5,"
              "deesser=i=0.2,"
              "acompressor=threshold=-22dB:ratio=2:attack=15:release=200:makeup=1.5,alimiter=limit=0.95")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", af, "-c:a", "pcm_f32le", out], check=True)
    return out
def audio():
    sr = 48000; N = int(DUR * sr); vo = load(enhance_vo(VOF)); y = np.zeros(N, np.float32)
    s0 = int(LEAD * sr); y[s0:s0 + len(vo)] += vo[: N - s0]
    vr = np.sqrt(np.mean(vo[np.abs(vo) > 0.01] ** 2)); bed = np.zeros(N, np.float32)
    def put(a, t, db, fade=0.02):
        i = int(t * sr)
        if i < 0: a = a[-i:]; i = 0                                             # effects timed just before frame 1
        a = a[: max(0, N - i)] * 10 ** (db / 20)
        if len(a) == 0: return
        f = int(fade * sr)
        if f > 1 and len(a) > 2 * f: a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f)
        bed[i:i + len(a)] += a
    def sfx(name, t, db, maxlen=None):
        a = load(SFXD + name + ".mp3"); a = a / (np.max(np.abs(a)) + 1e-9) * vr * 3.2
        if maxlen and len(a) > maxlen * sr:
            a = a[: int(maxlen * sr)].copy(); f = int(0.25 * sr); a[-f:] *= np.linspace(1, 0, f)
        put(a, t, db)
    def music(file, t0, t1, db, later=None):
        a = load(MUS + file); n = int((t1 - t0) * sr)
        while len(a) < n: a = np.concatenate([a, load(MUS + file)])
        a = a[:n] / (np.sqrt(np.mean(a[:n] ** 2)) + 1e-9) * vr
        if later:                                                              # (time, dB): ease down to a second level over 3 s
            ts, db2 = later; i = max(0, min(n, int((ts - t0) * sr))); r = min(int(3.0 * sr), n - i); g = np.ones(n, np.float32)
            k = 10 ** ((db2 - db) / 20); g[i:i + r] = np.linspace(1, k, r); g[i + r:] = k; a = a * g
        put(a, t0, db - (0 if t0 < 0.5 else 12), fade=2.5)                                         # owner 28 Nov: music 7 dB lower
    def loop(name, t0, t1, db):
        a = load(SFXD + name + ".mp3"); n = int((t1 - t0) * sr)
        while len(a) < n: a = np.concatenate([a, a])
        a = a[:n] / (np.sqrt(np.mean(a[:n] ** 2)) + 1e-9) * vr; put(a, t0, db, fade=1.5)
    # music beds (Kevin MacLeod, CC BY), about 19-22 dB under the voice
    # owner 25 Oct: "make the music more listened, a little louder, and much shown at the beginning": strong in the cold open, ~4 dB up after
    music("Eternity.mp3", 0.0, tl(3), -12); music("Marty Gots a Plan.mp3", tl(3), tl(33), -18)
    music("Inspired.mp3", tl(33), tl(50), -19); music("Dream Culture.mp3", tl(50), tl(65), -19); music("Vibing Over Venus.mp3", tl(65), tl(86), -18)
    music("Son Of A Rocket.mp3", tl(86), tl(95), -18); music("Daily Beetle.mp3", tl(95), tl(107), -18); music("Overcast.mp3", tl(107), tl(117), -19)
    music("Marty Gots a Plan.mp3", tl(117), tl(140), -18); music("Inspired.mp3", tl(140), tl(153), -19); music("Eternity.mp3", tl(153), tl(171), -19)
    music("Wallpaper.mp3", tl(171), tl(178), -18); music("Promises to Keep.mp3", tl(178), DUR, -17)
    for i, (key, (kind, a)) in enumerate(SHOTS):
        t0 = SHOT_T[i]
        if kind == "tcard":
            for j in range(len(a["big"])):
                if a["big"][j] != " ": sfx("typewriter_single_hit", t0 + 0.05 + j / 12, -20)
            sfx("clock_tick_single", t0, -16); sfx("whoosh_tunnel_reverb", t0 - 0.4, -26)
        elif kind == "kbp": sfx("paper_slide", t0, -19); sfx("camera_vintage_shutter", t0 + 0.12, -25)
        elif kind == "nmap":
            sfx("paper_page_turn", t0, -22)
            for op in a["ops"]:
                if op[0] == "pin" and op[4] >= 0: sfx("camera_classic_click", t0 + op[4], -22)
        elif kind == "doc":
            sfx("paper_slide", t0, -21)
            for q, k2 in a["marks"]:
                sfx("typewriter_soft_click", AT(k2), -22, maxlen=0.6)
                if a["rid"] in RADIO: sfx("radio_static_fx", AT(k2) - 0.05, -31, maxlen=0.9)
        elif kind == "counter":
            for k2, s in a["steps"]: sfx("hit_short_bass", AT(k2), -18, maxlen=1.2); sfx("clock_tick_single", AT(k2), -16)
        elif kind in ("kb", "vid", "vidp"): sfx("whoosh_fast_transition", t0 - 0.1, -32)
        elif kind == "midask":
            t1 = SHOT_T[i + 1]; wk = lambda w: (wt(a["ln"], w) - t0) if wt(a["ln"], w) is not None else None
            for tt, nm, db, ml in BA.mid_sfx(t1 - t0, wk("like"), wk("subscrib"), wk("comment")): sfx(nm, t0 + tt, db, maxlen=ml)
        elif kind == "end":
            wl, wsb = wt(ENDL + 1, "like"), wt(ENDL + 1, "subscrib")
            for tt, nm, db, ml in BA.end_sfx((wl - t0) if wl else None, (wsb - t0) if wsb else None): sfx(nm, t0 + tt, db, maxlen=ml)
    for i, (key, (kind, a)) in enumerate(SHOTS):
        if kind == "host": sfx("whoosh_fast_transition", SHOT_T[i] - 0.05, -21)
    for pk, pd, pe in POPS: sfx("whoosh_ghostly", AT(pk) - 0.15, -24, maxlen=0.8)
    for j, (ln, off, kind, a) in enumerate(OV):
        if kind == "stamp": sfx("hit_horror_drum", OVT[j], -14)
        if kind in ("typecenter", "typecenter_red", "list"): sfx("typewriter_typing_old", OVT[j], -26)
        if kind == "nameplate": sfx("typewriter_typing_old", OVT[j], -24, maxlen=1.2)
        if kind == "brand":
            for tt, nm, db, ml in BA.STAMP_SFX: sfx(nm, OVT[j] + tt, db, maxlen=ml)
        if kind == "subpop":
            for tt, nm, db, ml in BA.CHIP_SFX: sfx(nm, OVT[j] + tt, db, maxlen=ml)
        if kind == "badge": sfx("clock_tick_single", OVT[j], -20)
    sfx("hit_cinematic_deep_impact", 0.0, -12)                                   # the cold open starts on a hit
    EV = [(1, 0.0, 'hit_big_cinematic_impact', -16), (4, 'seventy', 'hit_cinematic_deep_impact', -16), (5, 'billion', 'hit_short_bass', -17), (11, 0.0, 'hit_short_bass', -18), (17, 'ten', 'hit_short_bass', -18), (20, 'door', 'whoosh_fast_transition', -20), (35, 'hundred', 'hit_short_bass', -18), (37, 'hollywood', 'hit_short_bass', -18), (40, 'forty', 'hit_cinematic_deep_impact', -17), (45, 'fifty', 'hit_short_bass', -18), (52, 0.0, 'hit_short_bass', -18), (56, 'ovation', 'hit_big_cinematic_impact', -16), (61, 'did', 'hit_short_bass', -18), (72, 'stopped', 'hit_cinematic_deep_impact', -17), (81, 0.0, 'hit_short_bass', -18), (83, 'number', 'hit_big_cinematic_impact', -16), (88, 'forty', 'hit_short_bass', -18), (91, 'twelve', 'sweep_terror_darkness', -25), (105, 'five', 'hit_short_bass', -18), (111, 'moving', 'metal_hammer_hit', -18), (125, 0.0, 'hit_short_bass', -18), (127, 'seven', 'hit_big_cinematic_impact', -15), (133, 'three', 'hit_short_bass', -17), (134, 'hundred', 'hit_cinematic_deep_impact', -16), (142, 'billion', 'hit_big_cinematic_impact', -16), (150, 'flop', 'hit_short_bass', -18), (154, 'close', 'sweep_terror_darkness', -25), (165, 'worst', 'hit_cinematic_deep_impact', -16), (172, 'number', 'hit_short_bass', -18), (176, 'billion', 'hit_big_cinematic_impact', -15), (184, -0.55, 'metal_hammer_hit', -16)]
    EV = [e for e in EV if os.path.exists(SFXD + e[2] + ".mp3")]
    for ln, off, name, db in EV: sfx(name, OT(ln, off), db, maxlen=4.0)
    y += bed; pk = np.max(np.abs(y)); y = y / max(pk, 1e-6) * 0.9
    sf.write(B + "mix_raw.wav", y, sr, subtype="FLOAT")
    sys.path.insert(0, "D:/why habibi/_style_kit/tools"); import audio_master as AM
    AM.master(B + "mix_raw.wav", B + "mix.wav", target=-14, tp=-1); print("audio", AM.measure(B + "mix.wav"))

def seg(i, n):
    a, b = NF * i // n, NF * (i + 1) // n
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-threads", "3", "-pix_fmt", "yuv420p", B + f"{SEGP}{i}.mp4"], stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write(frame(f / FPS).convert("RGB").tobytes())
    p.stdin.close(); p.wait(); print("seg done", i, flush=True)
SEGP = "cseg_" if COLOR else "seg_"
def final(n, name=None):
    name = name or "TheLastHours_30_Pixar_10_Million_Bet.mp4"
    with open(B + SEGP + "list.txt", "w") as f:
        for i in range(n): f.write(f"file '{SEGP}{i}.mp4'\n")
    os.makedirs("F:/LastHours_exports", exist_ok=True); out = "F:/LastHours_exports/" + name
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", B + SEGP + "list.txt", "-i", B + "mix.wav", "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", out], check=True); print(out)

CH = [(0, 'IPO day, 1995'), (10, 'The $10 million deal'), (21, 'Who they were'), (33, 'A computer nobody wanted'), (50, 'Luxo Jr.'), (65, 'Disney and Toy Story'), (86, 'The IPO'), (95, 'Five for five'), (107, 'The breakup with Eisner'), (117, "Iger's parade"), (125, '$7.4 billion'), (140, 'The golden run'), (153, 'Covid and the slump'), (162, 'Elio'), (171, '2026'), (178, 'What the files can tell you')]

if __name__ == "__main__":
    m = sys.argv[1]
    if m == "qa":
        prep()
        ts = [float(x) for x in sys.argv[2:]] or [(SHOT_T[i] + (SHOT_T[i + 1] if i + 1 < len(SHOTS) else DUR)) / 2 for i in range(len(SHOTS))]
        tiles = [frame(t).convert("RGB").resize((384, 216)) for t in ts]; cols = 6
        S = Image.new("RGB", (cols * 394, ((len(tiles) + cols - 1) // cols) * 236), (20, 20, 20))
        for i, (im, tt) in enumerate(zip(tiles, ts)):
            S.paste(im, ((i % cols) * 394, (i // cols) * 236)); ImageDraw.Draw(S).text(((i % cols) * 394 + 6, (i // cols) * 236 + 218), f"{tt:.1f}", fill=(255, 220, 90))
        out = B + ("qa.png" if len(sys.argv) > 2 else "qa_all.png"); S.save(out); print(out)
    elif m == "boxes":                                                           # which OCR text each DOC spotlight lands on
        for key, (kind, a) in SHOTS:
            if kind != "doc": continue
            for q, k2 in a["marks"]:
                b = ob(a["rid"], q); rows = ocr(a["rid"])
                txt = " / ".join(r["text"][:40] for r in rows if b and r["box"][1] >= b[1] - 2 and r["box"][3] <= b[3] + 2)
                print(a["rid"], q if isinstance(q, str) else "manual", "->", "NONE" if b is None else [int(v) for v in b], "|", txt[:150])
    elif m == "keys":                                                            # word keys whisper did not hear (they fall back to line start + 0.3 s)
        keys = [s[0] for s in SHOTS] + [(ln, off) for ln, off, _, _ in OV]
        for s in SHOTS:
            if s[1][0] == "counter": keys += [k for k, _ in s[1][1]["steps"]]
            if s[1][0] == "doc": keys += [k for _, k in s[1][1]["marks"]]
        for k in keys:
            if isinstance(k, tuple) and isinstance(k[1], str) and wt(k[0], k[1]) is None: print("MISSING", k, "|", LINES[k[0]][:80])
        gaps = [(SHOT_T[i + 1] - SHOT_T[i], i) for i in range(len(SHOTS) - 1)]
        print("shots", len(SHOTS), "longest", sorted(gaps)[-6:], "shortest", sorted(gaps)[:4])
        for g, i in sorted(gaps)[:8] + sorted(gaps)[-8:]: print(f"  {g:5.2f}s  #{i} {SHOTS[i][0]} {SHOTS[i][1][0]} {SHOTS[i][1][1].get('rid', '') if isinstance(SHOTS[i][1][1], dict) else ''}")
    elif m == "chapters":
        for i, (ln, name) in enumerate(CH):
            t = 0 if i == 0 else T[ln] - 0.12; print(f"{int(t // 60)}:{int(t % 60):02d} {name}")
    elif m == "times":
        for i in range(len(LINES)): print(f"{i:3d} {T[i]:7.2f} {LINES[i][:70]}")
        print("VO_END", VO_END, "DUR", DUR, "shots", len(SHOTS))
    elif m == "seg": seg(int(sys.argv[2]), int(sys.argv[3]))
    elif m == "segfrom":                                                         # re-render only the tail: frames from a fixed start to the (new) end into seg_<i>
        f0, i = int(sys.argv[2]), int(sys.argv[3])
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-threads", "3", "-pix_fmt", "yuv420p", B + f"{SEGP}{i}.mp4"], stdin=subprocess.PIPE)
        for f in range(f0, NF): p.stdin.write(frame(f / FPS).convert("RGB").tobytes())
        p.stdin.close(); p.wait(); print("segfrom done", f0, NF, flush=True)
    elif m == "audio": audio()
    elif m == "final": final(int(sys.argv[2]))
    elif m == "all":
        n = int(sys.argv[2]); env = dict(os.environ, PYTHONUTF8="1"); prep()
        low = getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0)
        ps = [subprocess.Popen([sys.executable, os.path.abspath(__file__), "seg", str(i), str(n)], env=env, creationflags=low) for i in range(n)]
        for p in ps: p.wait()
        if not os.environ.get("LH_KEEP_MIX"): audio()
        final(n)
    elif m == "prep": prep()

