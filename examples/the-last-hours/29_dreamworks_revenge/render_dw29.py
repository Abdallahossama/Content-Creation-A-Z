"""The Last Hours #29: DreamWorks, the studio built out of a grudge (Easter Sunday 3 Apr 1994, Frank Wells dies -> Eisner says no ->
DreamWorks SKG 12 Oct 1994 -> Shrek and the first Best Animated Feature Oscar -> 2014-15 crash -> Comcast, $3.8B, 2016).
Owner 27 Nov 2026: our own English version of an Omar Qany topic for US viewers, friend tone + NOAH host avatar (sparing).
Real images only: Wikimedia Commons (PD / CC BY / CC BY-SA, credits in CREDITS.md), White House (PD); Pexels labelled ILLUSTRATIVE.
Never shown: film clips, posters, characters, studio logos or signs, any woman. Facts: research/research.md.
  uv run --no-project --with pillow --with numpy --with soundfile python render_dw29.py times | qa [t..] | seg i n | audio | final n | all n | chapters | prep"""
import sys, os, re, json, math, glob, subprocess
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
sys.path.insert(0, "D:/Content-Creation-A-Z/tools/last-hours/mystery-shorts"); sys.path.insert(0, "D:/why habibi/_newchannel"); sys.path.insert(0, "D:/why habibi/_newchannel/02_halloween")
import lastkit as L
import vidclip as VC
from lastkit import W, H, FPS, INK, BONE, RED, STEEL, COND, TYPE, SER, ease, clamp01
sys.path.insert(0, "D:/why habibi/_newchannel/_cta"); import brand_patch as BP; import brand_anim as BA     # The File Keeper (docs/09)
sys.path.insert(0, "D:/why habibi/_newchannel/_tools"); import hostkit as HK      # Noah, the File Keeper (host avatar)
BP.LABEL["dw29"] = "FILE 29  ·  DREAMWORKS  ·  DISNEY SAID NO"; BP.NEXT["dw29"] = "A NEW FILE EVERY WEEK"
import mshorts as MS                                   # dark Natural-Earth maps (VMap / map_panel)
MS.PW, MS.PH = W, H; MS._VIG.clear(); MS._STATES = []  # no state lines
Image.MAX_IMAGE_PIXELS = None

ROOT = "D:/why habibi/_newchannel/29_dreamworks_revenge/"; M = ROOT + "media/"; B = ROOT + "build/"; os.makedirs(B, exist_ok=True)
SFXD = "D:/why habibi/_newchannel/sfx/"; MUS = "D:/why habibi/_music_library/"
LEAD = 0.8; TAIL = 5.0                                   # the File Keeper end card runs under the sign-off
NEXT = os.environ.get("LH_NEXT", "")
ENDL = 211                                                # the File Keeper sign-off line (the end card runs under it)                     # the next file named on the end card (empty: subscribe line)

# ------------------------------------------------------------------ narration timing (exact-zero gaps)
RAW = [l.strip() for l in open(ROOT + "vo_lines.txt", encoding="utf-8") if l.strip()]
LINES = [l for l in RAW if l != "##"]
VOF = os.environ.get("LH_VOF", ROOT + "vo/dw_vo_chatterbox.wav")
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
CROP = {"C6": (0.0, 0.3, 1.0, 1.0), "C9": (0.0, 0.22, 1.0, 1.0), "B6": (0.0, 0.0, 0.85, 1.0)}
ILL = "ILLUSTRATIVE  ·  PEXELS"
TB = {"B1": "JEFFREY KATZENBERG, 2014  ·  WTTC (CC BY 2.0)", "B3": "JEFFREY KATZENBERG, 2014  ·  WIKIMEDIA COMMONS", "B4": "JEFFREY KATZENBERG, 2022  ·  WIKIMEDIA COMMONS",
      "B5": "JEFFREY KATZENBERG, 2007  ·  WIKIMEDIA COMMONS", "B6": "OBAMA AND KATZENBERG, WHITE HOUSE, 2014  ·  WHITE HOUSE (PD)",
      "B7": "NATIONAL MEDAL OF ARTS, 2014  ·  WHITE HOUSE (PD)", "B8": "NATIONAL MEDAL OF ARTS, 2014  ·  WHITE HOUSE (PD)",
      "B9": "STEVEN SPIELBERG, 1999  ·  U.S. DEPT. OF DEFENSE (PD)", "B10": "STEVEN SPIELBERG, 2017  ·  GAGE SKIDMORE (CC BY-SA)", "B11": "STEVEN SPIELBERG, 2011  ·  WIKIMEDIA COMMONS",
      "B13": "DAVID GEFFEN, 1973  ·  WIKIMEDIA COMMONS", "B14": "MICHAEL EISNER, c. 1977  ·  WIKIMEDIA COMMONS (PD)", "B15": "MICHAEL EISNER, 2010  ·  WIKIMEDIA COMMONS",
      "B16": "PAUL ALLEN, 2013  ·  WIKIMEDIA COMMONS", "B17": "PAUL ALLEN, 2011  ·  WIKIMEDIA COMMONS", "B18": "JERRY SEINFELD, 1997  ·  WIKIMEDIA COMMONS",
      "B19": "CHRIS MELEDANDRI, 2023  ·  WIKIMEDIA COMMONS", "B20": "JOHN LASSETER, 2011  ·  WIKIMEDIA COMMONS", "B21": "JOHN LASSETER, 2002  ·  WIKIMEDIA COMMONS",
      "C1": "PDI/DREAMWORKS, REDWOOD CITY, 2010  ·  WIKIMEDIA COMMONS", "C2": "PDI/DREAMWORKS, REDWOOD CITY  ·  WIKIMEDIA COMMONS", "C3": "PDI/DREAMWORKS, REDWOOD CITY  ·  WIKIMEDIA COMMONS",
      "C5": "PACIFIC SHORES CENTER, REDWOOD CITY  ·  WIKIMEDIA COMMONS", "C6": "DREAMWORKS ANIMATION, GLENDALE, 2014  ·  WIKIMEDIA COMMONS",
      "C7": "WALT DISNEY STUDIOS, BURBANK  ·  WIKIMEDIA COMMONS", "C9": "DISNEY / ABC BUILDING, BURBANK  ·  WIKIMEDIA COMMONS",
      "C10": "WALT DISNEY'S OFFICE, RESTORED  ·  WIKIMEDIA COMMONS", "C11": "BURBANK FROM THE AIR, 2014  ·  WIKIMEDIA COMMONS",
      "C12": "COMCAST CENTER, PHILADELPHIA  ·  WIKIMEDIA COMMONS", "C13": "COMCAST CENTER, PHILADELPHIA, 2007  ·  WIKIMEDIA COMMONS",
      "C14": "CENTER CITY, PHILADELPHIA, 2024  ·  WIKIMEDIA COMMONS", "C15": "COMCAST CENTERS, PHILADELPHIA, 2025  ·  WIKIMEDIA COMMONS",
      "C17": "UNIVERSAL STUDIOS BACKLOT, 2008  ·  WIKIMEDIA COMMONS", "C18": "UNIVERSAL STUDIOS BACKLOT, 2011  ·  WIKIMEDIA COMMONS",
      "C19": "NEW YORK STOCK EXCHANGE  ·  WIKIMEDIA COMMONS", "C20": "NEW YORK STOCK EXCHANGE, 2015  ·  WIKIMEDIA COMMONS",
      "M1": "LAMOILLE CANYON, RUBY MOUNTAINS  ·  BLM (PD)", "M2": "RUBY MOUNTAINS IN WINTER  ·  WIKIMEDIA COMMONS", "M3": "RUBY MOUNTAINS, NEVADA  ·  WIKIMEDIA COMMONS",
      "M4": "LAMOILLE CANYON FROM THE AIR  ·  WIKIMEDIA COMMONS", "M5": "LAMOILLE CANYON FROM THE AIR  ·  WIKIMEDIA COMMONS",
      "M6": "RUBY MOUNTAINS, APRIL 2009  ·  WIKIMEDIA COMMONS", "M8": "NEVADA FROM THE ISS, 2008  ·  NASA (PD)", "M10": "THE RUBY MOUNTAINS, NEVADA  ·  WIKIMEDIA COMMONS"}
for _r in ["E%d" % i for i in range(1, 30)]: TB[_r] = ILL
def DT(rid):
    m = re.match(r"(A\d+)", rid); return TB.get(rid) or TB.get(m.group(1) if m else rid, "THE RECORD")
def KB(rid, crop=None, z=(1.03, 1.13), c0=(0.5, 0.5), c1=None, tag=None, dim=0.0): return ("kb", dict(rid=rid, crop=crop or CROP.get(rid), z=z, c0=c0, c1=c1 or c0, tag=tag or TB.get(rid), dim=dim))
def KBP(rid, crop=None, h=880, rot=-1.5, tag=None, x=0.5): return ("kbp", dict(rid=rid, crop=crop or CROP.get(rid), h=h, rot=rot, tag=tag or DT(rid), x=x))
def TCARD(big, sub, bg): return ("tcard", dict(big=big, sub=sub, bg=bg))
def NMAP(view, ops=(), z=(1.0, 1.06), c0=(0.5, 0.5), c1=None): return ("nmap", dict(view=view, ops=list(ops), z=z, c0=c0, c1=c1 or c0))
def TOON(rid, num=None, sub=None, red=False): return ("toon", dict(rid=rid, num=num, sub=sub, red=red))
def COUNTER(steps, sub, bg, red=False, size=420): return ("counter", dict(steps=steps, sub=sub, bg=bg, red=red, size=size))
def DOC(rid, marks, zoom=1.0, tag=None): return ("doc", dict(rid=rid, marks=marks, zoom=zoom, tag=tag or DT(rid)))
CROPV = {}
LIFT = {'E16': 0.7, 'E15': 0.75, 'E3': 0.75, 'E19': 0.7, 'E26': 0.7}                     # gamma: below 1 lifts the dark clips (LESSONS 34)
def VID(rid, at=0.0, speed=1.0, look="grade", z=(1.0, 1.06), c=(0.5, 0.5), crop=None, tag=None, dim=0.0):
    return ("vid", dict(rid=rid, at=at, speed=speed, look=look, z=z, c=c, crop=crop or CROPV.get(rid), tag=tag or TB.get(rid), dim=dim, lift=LIFT.get(rid)))
def GHOST(bg, fg, crop, z=(1.0, 1.08), tag=None): return ("ghost", dict(bg=bg, fg=fg, crop=crop, z=z, tag=tag))
def VIDP(rid, at=0.0, speed=1.0, h=560, bg="C10", tag=None): return ("vidp", dict(rid=rid, at=at, speed=speed, h=h, bg=bg, tag=tag or TB.get(rid)))

RUBY, BURBANK, GLENDALE, REDWOOD, PHILLY, SHANGHAI = (-115.45, 40.6), (-118.31, 34.18), (-118.25, 34.15), (-122.24, 37.52), (-75.17, 39.95), (121.47, 31.23)
V_WEST, V_US, V_LA = (-120.0, 36.0, 30.0), (-97.0, 38.5, 34.0), (-118.3, 34.17, 0.5)
def HOST(expr, name=None): return ("host", dict(expr=expr, name=name))
SHOTS = [
 # COLD OPEN (0-9)
 (0, KB("C11", z=(1.02, 1.12))),                                               # frame 1: Burbank from the air
 ((0, "number|two"), KB("B14", z=(1.03, 1.1), dim=0.1)),
 (1, TCARD("EASTER SUNDAY", "Sunday, 3 April 1994  ·  the Ruby Mountains, Nevada", "M2")),
 (2, VID("E28", at=1.0)),
 ((2, "ruby|mountains"), KB("M4", z=(1.02, 1.1))),
 (3, KB("E20", z=(1.04, 1.14), dim=0.1)),
 ((3, "board|wells"), KB("M6", z=(1.03, 1.12), dim=0.25)),
 (4, KB("C7", z=(1.02, 1.1))),
 (5, KB("B1", z=(1.03, 1.12), c0=(0.4, 0.35))),
 (6, KB("E23", z=(1.02, 1.1))),
 (7, VID("E27", at=1.0)),
 ((7, "twenty|years"), KB("E1", z=(1.03, 1.12))),
 (8, COUNTER([((8, "three|billion"), "$3.8 BILLION")], "THE SALE, 2016", "C12", size=260)),
 (9, HOST("wave", ("NOAH", "THE FILE KEEPER"))),
 # BURBANK 1994 (10-27)
 (10, TCARD("MONDAY MORNING", "Monday, 4 April 1994  ·  Disney, Burbank", "C7")),
 (11, KB("C7", z=(1.06, 1.2), c0=(0.55, 0.5))),
 ((11, "chairman|michael"), KB("B14", z=(1.02, 1.1))),
 (12, KB("C10", z=(1.03, 1.12), dim=0.15)),
 (13, KB("B5", z=(1.02, 1.1))),
 (14, KB("E9", z=(1.03, 1.12))),
 (15, KB("E10", z=(1.02, 1.1))),
 ((15, "lion"), KB("E24", z=(1.03, 1.12))),
 (16, KB("E11", z=(1.03, 1.12))),
 (17, HOST("laugh")),
 (18, KB("B4", z=(1.02, 1.1), c0=(0.62, 0.3))),
 (19, KB("B15", z=(1.03, 1.12))),
 (20, KB("B14", z=(1.06, 1.18), c0=(0.5, 0.3))),
 (21, KB("C10", z=(1.06, 1.16), c0=(0.4, 0.5), dim=0.2)),
 (22, HOST("serious")),
 (23, KB("E2", z=(1.03, 1.12))),
 (24, KB("E16", z=(1.03, 1.12), dim=0.1)),
 (25, TCARD("WED 24 AUG 1994", "Disney announces Katzenberg is leaving", "C11")),
 (26, KB("B1", z=(1.08, 1.2), c0=(0.35, 0.3), dim=0.15)),
 (27, KB("E18", z=(1.02, 1.1))),
 # SKG (28-40)
 (28, KB("E19", z=(1.02, 1.1))),
 (29, KB("B9", z=(1.03, 1.12))),
 (30, KB("B11", z=(1.03, 1.12))),
 (31, KB("B13", z=(1.03, 1.12))),
 (32, TCARD("WED 12 OCT 1994", "Spielberg, Katzenberg, Geffen announce a new studio", "C17")),
 (33, KB("C17", z=(1.03, 1.12))),
 (34, COUNTER([((34, "thirty"), "$33M  ×  3")], "EACH FOUNDER'S OWN MONEY", "E8", size=260)),
 (35, KB("B16", z=(1.03, 1.12))),
 ((35, "five|hundred"), COUNTER([((35, "five|hundred"), "$500,000,000")], "PAUL ALLEN, CO-FOUNDER OF MICROSOFT", "E6", size=220)),
 (36, COUNTER([((36, "three"), "+ $300,000,000")], "CJ GROUP, SOUTH KOREA", "E8", size=220)),
 (37, KB("C18", z=(1.03, 1.12))),
 (38, KB("E13", z=(1.03, 1.12))),
 (39, KB("B10", z=(1.03, 1.12))),
 (40, HOST("smirk")),
 # ARTISTS + LAWSUIT (41-48)
 (41, KB("E9", z=(1.06, 1.16), c0=(0.6, 0.5))),
 (42, KB("E12", z=(1.03, 1.12))),
 (43, KB("C9", z=(1.02, 1.1))),
 (44, KB("E7", z=(1.03, 1.12))),
 (45, KB("B5", z=(1.05, 1.15), c0=(0.45, 0.4))),
 (46, KB("E25", z=(1.03, 1.12))),
 (47, KB("E25", z=(1.1, 1.2), c0=(0.5, 0.6), dim=0.15)),
 (48, COUNTER([((48, "two|hundred"), "~$250,000,000")], "THE 1999 SETTLEMENT  ·  AN ESTIMATE, TERMS CONFIDENTIAL", "E6", size=230)),
 # PIXAR + ANTZ (49-62)
 (49, KB("E14", z=(1.03, 1.12))),
 (50, KB("E13", z=(1.05, 1.15), c0=(0.4, 0.5))),
 (51, KB("E1", z=(1.04, 1.14))),
 (52, NMAP(V_WEST, ops=[("pin", *REDWOOD, "PDI  ·  SILICON VALLEY", 0.3), ("pin", *GLENDALE, "DREAMWORKS  ·  LOS ANGELES", 1.0)])),
 ((52, "pacific|data"), KB("C5", z=(1.02, 1.1))),
 (53, HOST("think")),
 (54, KB("B21", z=(1.03, 1.12))),
 (55, KB("C1", z=(1.03, 1.12))),
 (56, TCARD("ANTZ", "with a Z  ·  DreamWorks / PDI, 1998", "C2")),
 (57, KB("B20", z=(1.03, 1.12))),
 (58, KB("E17", z=(1.02, 1.1))),
 (59, TCARD("WED 25 NOV 1998", "A Bug's Life  ·  Pixar / Disney", "E3")),
 (60, TCARD("FRI 2 OCT 1998", "Antz  ·  DreamWorks  ·  almost 8 weeks earlier", "E2")),
 (61, COUNTER([((61, "hundred|seventy"), "$172M")], "ANTZ, WORLDWIDE", "E3", size=300)),
 (62, KB("C3", z=(1.03, 1.12))),
 # PRINCE OF EGYPT / EL DORADO (63-70)
 (63, KB("E10", z=(1.05, 1.15), c0=(0.4, 0.5))),
 (64, KB("E24", z=(1.05, 1.15), c0=(0.5, 0.4))),
 (65, COUNTER([((65, "two|hundred"), "$218M")], "THE PRINCE OF EGYPT  ·  + AN OSCAR FOR BEST SONG", "E1", size=300)),
 (66, KB("E2", z=(1.02, 1.1))),
 (67, COUNTER([((67, "ninety"), "COST $95M"), ((67, "seventy"), "MADE $76M")], "THE ROAD TO EL DORADO, 2000", "E7", red=True, size=220)),
 (68, KB("E3", z=(1.06, 1.16), dim=0.25)),
 (69, KB("E18", z=(1.03, 1.12))),
 (70, HOST("smirk")),
 # SHREK (71-90)
 (71, KB("E11", z=(1.03, 1.12))),
 (72, KB("E14", z=(1.04, 1.14))),
 (73, KB("C7", z=(1.05, 1.15), c0=(0.4, 0.5), dim=0.15)),
 (74, KB("E15", z=(1.02, 1.1))),
 (75, KB("B14", z=(1.03, 1.12))),
 (76, KB("B15", z=(1.05, 1.15))),
 (77, KB("E17", z=(1.04, 1.14), dim=0.1)),
 (78, KB("E24", z=(1.03, 1.12))),
 (79, TCARD("DECEMBER 1997", "Chris Farley dies, aged 33", "E3")),
 (80, KB("E13", z=(1.06, 1.16), c0=(0.6, 0.5))),
 (81, KB("E12", z=(1.04, 1.14))),
 (82, KB("E7", z=(1.04, 1.14))),
 (83, HOST("laugh")),
 (84, TCARD("FRI 18 MAY 2001", "Shrek opens in America", "E1")),
 (85, COUNTER([((85, "four|hundred"), "$484M")], "SHREK, WORLDWIDE", "E1", size=300)),
 (86, KB("E2", z=(1.03, 1.12))),
 (87, TCARD("24 MARCH 2002", "The first Oscar for Best Animated Feature", "E24")),
 (88, KB("E3", z=(1.03, 1.12))),
 (89, KB("B1", z=(1.04, 1.14), c0=(0.4, 0.35))),
 (90, KB("B14", z=(1.06, 1.16), dim=0.2)),
 # WOBBLE (91-97)
 (91, KB("E5", z=(1.03, 1.12))),
 (92, VID("E29", at=2.0)),
 (93, KB("E24", z=(1.06, 1.16), c0=(0.4, 0.5))),
 (94, KB("E4", z=(1.04, 1.14))),
 (95, KB("E13", z=(1.03, 1.12))),
 (96, COUNTER([((96, "eight|hundred"), "$850M+")], "FINDING NEMO, 2003  ·  PIXAR / DISNEY", "E2", size=280)),
 (97, KB("C9", z=(1.03, 1.12))),
 # SHREK 2 + IPO (98-107)
 (98, TCARD("MAY 2004", "Shrek 2", "E1")),
 (99, COUNTER([((99, "hundred|eight"), "$108M")], "SHREK 2  ·  FIRST US WEEKEND  ·  AN ANIMATION RECORD", "E2", size=300)),
 (100, COUNTER([((100, "nine"), "$900M+")], "SHREK 2, WORLDWIDE", "E6", size=300)),
 (101, KB("E1", z=(1.05, 1.15))),
 (102, COUNTER([((102, "six"), "$630M")], "THE INCREDIBLES  ·  PIXAR / DISNEY", "E3", size=300)),
 (103, COUNTER([((103, "three|hundred"), "+$300M")], "SHREK 2 OVER THE INCREDIBLES", "E8", size=300)),
 (104, KB("C11", z=(1.06, 1.16), c0=(0.6, 0.5), dim=0.15)),
 (105, HOST("smirk")),
 (106, KB("C20", z=(1.03, 1.12))),
 (107, COUNTER([((107, "d|w|a"), "NYSE: DWA")], "OCTOBER 2004  ·  $28 A SHARE", "C19", size=260)),
 # PARAMOUNT + FLUSHED AWAY (108-120)
 (108, KB("E16", z=(1.03, 1.12))),
 (109, KB("E24", z=(1.04, 1.14))),
 (110, KB("C17", z=(1.03, 1.12))),
 (111, COUNTER([((111, "eight"), "8%")], "PARAMOUNT'S FEE  ·  OF REVENUE, HIT OR FLOP", "E7", size=380)),
 (112, KB("E8", z=(1.03, 1.12))),
 (113, VID("E27", at=3.0)),
 (114, TCARD("2006", "Flushed Away", "E3")),
 (115, KB("E10", z=(1.03, 1.12))),
 (116, COUNTER([((116, "hundred|fifty"), "COST ~$150M"), ((116, "seventy"), "MADE ~$178M")], "FLUSHED AWAY, WORLDWIDE", "E7", size=220)),
 (117, HOST("think")),
 (118, KB("E2", z=(1.04, 1.14))),
 (119, KB("E4", z=(1.04, 1.14))),
 (120, COUNTER([((120, "hundred|nine"), "−$109M")], "THE WRITE-DOWN  ·  DWA 10-K, 2006", "E7", red=True, size=320)),
 # BEE MOVIE, PANDA, DRAGON (121-133)
 (121, COUNTER([((121, "eight"), "$813M")], "SHREK THE THIRD, 2007", "E6", size=300)),
 (122, KB("E15", z=(1.02, 1.1))),
 (123, KB("B18", z=(1.03, 1.12))),
 (124, KB("B10", z=(1.03, 1.12))),
 (125, KB("B18", z=(1.08, 1.18), c0=(0.5, 0.35))),
 (126, HOST("laugh")),
 (127, TCARD("JUNE 2008", "Kung Fu Panda", "E1")),
 (128, KB("E9", z=(1.04, 1.14))),
 (129, COUNTER([((129, "six"), "$631M")], "KUNG FU PANDA  ·  BEATS WALL-E AND BOLT", "E8", size=300)),
 (130, TCARD("MARCH 2010", "How to Train Your Dragon", "E2")),
 (131, KB("E12", z=(1.04, 1.14))),
 (132, COUNTER([((132, "five"), "~$495M")], "HOW TO TRAIN YOUR DRAGON", "E6", size=300)),
 (133, KB("B5", z=(1.06, 1.16), c0=(0.55, 0.4))),
 # KATZENBERG'S BETS (134-149)
 (134, KB("B3", z=(1.03, 1.12))),
 (135, KB("E1", z=(1.06, 1.16))),
 (136, KB("B5", z=(1.04, 1.14))),
 (137, KB("E2", z=(1.06, 1.16), c0=(0.5, 0.6))),
 (138, KB("E5", z=(1.03, 1.12))),
 (139, KB("E3", z=(1.04, 1.14), dim=0.2)),
 (140, NMAP((112.0, 32.0, 40.0), ops=[("pin", *SHANGHAI, "SHANGHAI", 0.3)])),
 (141, KB("E19", z=(1.03, 1.12))),
 (142, COUNTER([((142, "five"), "$500M+")], "KUNG FU PANDA 3, 2016", "E8", size=300)),
 (143, KB("E14", z=(1.04, 1.14))),
 (144, COUNTER([((144, "three|hundred"), "300+ HOURS")], "NETFLIX DEAL, 2013", "E15", size=260)),
 (145, COUNTER([((145, "thirty"), "$33M")], "AWESOMENESSTV, 2013  ·  UP FRONT", "E7", size=320)),
 (146, HOST("shock")),
 (147, KB("B4", z=(1.02, 1.1), c0=(0.62, 0.3))),
 (148, KB("E4", z=(1.04, 1.14))),
 (149, KB("E16", z=(1.04, 1.14), dim=0.15)),
 ((149, "before|open"), ("midask", dict(bg="E1", ln=149))),                  # the spoken mid-video ask (owner rule 29 Oct), at the cliffhanger
 # MARKET CHANGES (150-164)
 (150, KB("E18", z=(1.03, 1.12))),
 (151, KB("B19", z=(1.03, 1.12))),
 (152, KB("E8", z=(1.03, 1.12))),
 (153, COUNTER([((153, "three|hundred"), "$320M")], "MEGAMIND, 2010", "E3", size=300)),
 (154, COUNTER([((154, "five|hundred"), "$555M")], "PUSS IN BOOTS, 2011", "E6", size=300)),
 (155, KB("E1", z=(1.03, 1.12))),
 (156, KB("C11", z=(1.04, 1.14))),
 (157, KB("C6", z=(1.03, 1.12))),
 (158, KB("C20", z=(1.04, 1.14))),
 (159, KB("E4", z=(1.05, 1.15))),
 (160, TCARD("NOVEMBER 2012", "Rise of the Guardians", "E3")),
 (161, COUNTER([((161, "eighty"), "−$87M")], "THE WRITE-DOWN  ·  DWA 10-K, 2012", "E7", red=True, size=320)),
 (162, KB("E5", z=(1.06, 1.16), dim=0.15)),
 (163, KB("C17", z=(1.04, 1.14))),
 (164, KB("E8", z=(1.04, 1.14))),
 # OBAMA 2013 (165-173)
 (165, HOST("think")),
 (166, KB("C6", z=(1.05, 1.15))),
 ((166, "obama"), KB("B6", z=(1.03, 1.12))),
 (167, KB("E14", z=(1.04, 1.14))),
 (168, KB("B7", z=(1.03, 1.12))),
 (169, KB("E19", z=(1.04, 1.14))),
 (170, KB("E5", z=(1.04, 1.14), dim=0.15)),
 (171, KB("C9", z=(1.04, 1.14))),
 (172, COUNTER([((172, "billion"), "$1 BILLION+")], "FROZEN, 2013  ·  DISNEY", "E8", size=280)),
 (173, KB("E3", z=(1.04, 1.14), dim=0.2)),
 # 2014-15 CRASH (174-183)
 (174, KB("E4", z=(1.06, 1.16), dim=0.1)),
 (175, KB("E5", z=(1.03, 1.12))),
 (176, KB("C19", z=(1.04, 1.14), dim=0.2)),
 (177, KB("E15", z=(1.04, 1.14), dim=0.15)),
 (178, COUNTER([((178, "three|point|four"), "~$3.4B")], "SOFTBANK TALKS, SEPT 2014  ·  OVER IN DAYS", "E6", size=300)),
 (179, KB("E16", z=(1.04, 1.14))),
 (180, TCARD("JANUARY 2015", "DreamWorks Animation restructures", "C1")),
 (181, COUNTER([((181, "five|hundred"), "~500 JOBS")], "CUT  ·  DWA FILING, 22 JAN 2015", "E17", red=True, size=280)),
 (182, KB("C2", z=(1.03, 1.12))),
 (183, KB("C3", z=(1.06, 1.18), c0=(0.5, 0.3), dim=0.2)),
 # COMCAST (184-195)
 (184, TCARD("TUE 26 APR 2016", "The news leaks", "E26")),
 (185, KB("C12", z=(1.03, 1.12))),
 (186, COUNTER([((186, "forty"), "$41 A SHARE"), ((186, "three|point"), "$3.8 BILLION")], "COMCAST BUYS DREAMWORKS ANIMATION", "C13", size=240)),
 (187, KB("C14", z=(1.03, 1.12))),
 (188, KB("C18", z=(1.03, 1.12))),
 (189, KB("B19", z=(1.04, 1.14))),
 (190, KB("B3", z=(1.04, 1.14))),
 (191, HOST("think")),
 (192, KB("C11", z=(1.03, 1.12))),
 (193, KB("B1", z=(1.04, 1.14), c0=(0.4, 0.35))),
 (194, KB("C6", z=(1.04, 1.14))),
 (195, HOST("smirk")),
 # AFTER (196-204)
 (196, KB("B4", z=(1.02, 1.1), c0=(0.62, 0.3))),
 (197, KB("E14", z=(1.05, 1.15))),
 (198, COUNTER([((198, "one|point"), "$1.75 BILLION")], "RAISED FOR QUIBI", "E6", size=260)),
 (199, KB("E19", z=(1.05, 1.15))),
 (200, TCARD("OCTOBER 2020", "Quibi announces it is shutting down", "E15")),
 (201, KB("E3", z=(1.04, 1.14), dim=0.2)),
 (202, KB("C6", z=(1.05, 1.15), c0=(0.6, 0.5))),
 (203, KB("E1", z=(1.04, 1.14))),
 (204, KB("E23", z=(1.03, 1.12))),
 # CLOSE (205-211) + END
 (205, KB("E16", z=(1.03, 1.12))),
 (206, KB("M2", z=(1.03, 1.12), dim=0.2)),
 (207, KB("E6", z=(1.04, 1.14), dim=0.15)),
 (208, KB("C10", z=(1.04, 1.14), dim=0.2)),
 (209, KB("B1", z=(1.03, 1.1), c0=(0.4, 0.35))),
 (210, HOST("smirk")),
 ((ENDL, -0.7), ("end", {})),
]

# ---- owner 29 Nov: show what we talk about (Omar vibe): logos for films, character cut-outs, numbers beside them
TOONS = [
 ((7, "shrek"), TOON("Pshrek")), ((7, "kung"), TOON("Pkfp")), ((7, "dragon"), TOON("Phttyd")),
 (15, TOON("Llittlemermaid")), ((15, "beauty"), TOON("Lbeauty")), ((15, "lion"), TOON("Plionking")),
 (23, TOON("Plionking")), (33, TOON("Ldwa")),
 (50, TOON("Ptoystory", num="NOV 1995", sub="PIXAR  ·  FOR DISNEY")),
 ((54, "bugs"), TOON("Pbugslife")),
 (56, TOON("Pantz", num="1998", sub="DREAMWORKS  ·  PDI")),
 (59, TOON("Pbugslife", num="NOV 25", sub="1998  ·  PIXAR / DISNEY")),
 (60, TOON("Pantz", num="OCT 2", sub="1998  ·  ~8 WEEKS EARLIER")),
 (61, TOON("Pantz", num="$172M", sub="WORLDWIDE")), ((61, "bug"), TOON("Pbugslife", num="$363M", sub="WORLDWIDE")),
 (64, TOON("Pegypt")), (65, TOON("Pegypt", num="$218M", sub="+ OSCAR, BEST SONG")),
 (71, TOON("Pshrek")), (66, TOON("Pdorado")), ((122, "bee"), TOON("Pbee")),
 (84, TOON("Pshrek", num="MAY 18", sub="2001  ·  OPENS IN AMERICA")),
 (85, TOON("Pshrek", num="$484M", sub="WORLDWIDE")),
 (88, TOON("Pmonsters", num="NOMINEE", sub="PIXAR / DISNEY")),
 (89, TOON("Pshrek", num="WINNER", sub="FIRST BEST ANIMATED FEATURE")),
 (92, TOON("Pspirit", num="2002", sub="OSCAR NOMINEE")), (93, TOON("Lsinbad", num="2003")),
 (96, TOON("Pnemo", num="$850M+", sub="PIXAR / DISNEY  ·  2003")),
 (98, TOON("Pshrek2")),
 (99, TOON("Pshrek2", num="$108M", sub="FIRST US WEEKEND  ·  A RECORD")),
 (100, TOON("Pshrek2", num="$900M+", sub="WORLDWIDE")),
 (102, TOON("Pincredibles", num="$630M", sub="PIXAR / DISNEY")),
 (113, TOON("Lmadagascar", num="2005", sub="A BIG HIT")), ((113, "penguins"), TOON("Ppenguins")),
 ((115, "aardman"), TOON("Laardman")),
 (121, TOON("Pshrek3", num="$813M", sub="2007")),
 (127, TOON("Pkfp")),
 (129, TOON("Pkfp", num="$631M", sub="BEATS WALL-E AND BOLT")),
 (130, TOON("Phttyd", num="2010")), (132, TOON("Phttyd", num="~$495M", sub="WORLDWIDE")),
 (142, TOON("Pkfp3", num="$500M+", sub="2016")),
((151, "despicable"), TOON("Pdespicable")),
 (152, TOON("Pdespicable", num="$500M+", sub="ON A MUCH SMALLER BUDGET")),
 (153, TOON("Pmegamind", num="$320M", sub="2010")),
 (154, TOON("Ppuss", num="$555M", sub="2011")), ((154, "kung"), TOON("Pkfp2", num="$665M", sub="KUNG FU PANDA 2")),
 (160, TOON("Protg", num="NOV 2012")),
 (170, TOON("Pturbo", num="2013", sub="ANOTHER WRITE-DOWN", red=True)),
 (171, TOON("Lfrozen")), (172, TOON("Lfrozen", num="$1B+", sub="DISNEY  ·  2013")),
 ((172, "despicable"), TOON("Pdespicable2", num="~$970M", sub="ILLUMINATION")),
 (175, TOON("Ppeabody", num="LOSS", sub="2014", red=True)), ((175, "dragon"), TOON("Phttyd2", num="2014", sub="GOOD, NOT ENOUGH")),
 ((175, "penguins"), TOON("Ppenguins", num="MISS", sub="2014", red=True)),
 (198, TOON("Lquibi", num="$1.75B", sub="RAISED")),
 (202, TOON("Ptrolls")), ((202, "bad"), TOON("Pbadguys")), ((202, "puss"), TOON("Ppuss")),
 (203, TOON("Pwildrobot", num="3 OSCAR", sub="NOMINATIONS  ·  2024")), ((203, "flow"), TOON("Lflow", num="WINNER", sub="BEST ANIMATED FEATURE")),
]
_tk = {k for k, _ in TOONS}; SHOTS = [x for x in SHOTS if x[0] not in _tk] + TOONS
POPS = [((17, "breakfast"), 1.5, "laugh"), ((48, "anyway"), 1.4, "shock"), ((89, "shrek"), 1.4, "smirk"), ((120, "nine"), 1.5, "disappointed"),
        ((172, "billion"), 1.4, "shock"), ((200, "shutting"), 1.5, "disappointed")]
SHOTS.sort(key=lambda s: KT(s[0]))
SHOT_T = [KT(s[0]) for s in SHOTS]; SHOT_T[0] = 0.0          # the cold open owns frame 1

OV = [
 (0, -0.8, "hookleft", ("THE NUMBER TWO DIES.", "THE ANSWER: NO.")),
 (1, 0.0, "badge", "SUN 3 APR 1994"),
 (3, "wells", "nameplate", ("FRANK WELLS", "PRESIDENT, THE WALT DISNEY COMPANY  ·  NO FREE PHOTO")),
 (5, "katzenberg", "nameplate", ("JEFFREY KATZENBERG", "CHAIRMAN, WALT DISNEY STUDIOS")),
 (10, 0.0, "badge", "MON 4 APR 1994"),
 (11, "eisner", "nameplate", ("MICHAEL EISNER", "CHAIRMAN AND CEO, DISNEY")),
 (19, "maybe", "quote", ("“Maybe he did.”", "MICHAEL EISNER, ASKED ABOUT THE PROMISE  ·  VANITY FAIR, 1994")),
 (20, "no", "typecenter_red", "NO."),
 (24, "quadruple|bypass", "under", "EMERGENCY QUADRUPLE BYPASS  ·  JULY 1994"),
 (25, 0.0, "badge", "WED 24 AUG 1994"),
 (29, "spielberg", "nameplate", ("STEVEN SPIELBERG", "JAWS  ·  E.T.  ·  JURASSIC PARK")),
 (31, "geffen", "nameplate", ("DAVID GEFFEN", "RECORD LABELS  ·  BILLIONAIRE")),
 (32, 0.0, "badge", "WED 12 OCT 1994"),
 (39, "medal", "under", "DREAMWORKS INTERACTIVE  ·  SOLD TO EA, FEB 2000"),
 (46, "sued", "under", "KATZENBERG v. THE WALT DISNEY COMPANY  ·  LOS ANGELES, 1996"),
 (52, "pacific|data", "under", "PDI  ·  DREAMWORKS BUYS 40% IN THE 1990s, MAJORITY IN 2000"),
 (54, "lasseter", "nameplate", ("JOHN LASSETER", "PIXAR  ·  HIS ACCOUNT")),
 (57, "betrayed", "under", "LASSETER'S ACCOUNT  ·  KATZENBERG'S SIDE DISPUTES IT"),
 (75, "whispered", "under", "A HOLLYWOOD RUMOUR  ·  NEVER CONFIRMED"),
 (81, "scottish", "typecenter", "“DO IT AGAIN. SCOTTISH.”"),
 (84, 0.0, "badge", "FRI 18 MAY 2001"),
 (87, 0.0, "badge", "24 MAR 2002"),
 (94, "sinks", "under", "SINBAD (2003)  ·  DREAMWORKS REPORTED A $125M LOSS FOR THE YEAR"),
 (98, 0.0, "badge", "MAY 2004"),
 (101, "highest", "under", "THE HIGHEST-GROSSING ANIMATED FILM UNTIL TOY STORY 3 (2010)"),
 (110, "paramount", "under", "PARAMOUNT BUYS LIVE-ACTION DREAMWORKS  ·  DEC 2005  ·  ~$1.6B"),
 (118, "half", "list", ("THEATERS: ~HALF", "MARKETING", "DISTRIBUTOR'S FEE")),
 (123, "seinfeld", "nameplate", ("JERRY SEINFELD", "COMEDIAN  ·  BEE MOVIE, 2007")),
 (125, "cannes", "under", "CANNES, THU 17 MAY 2007  ·  ON A WIRE, IN A BEE SUIT"),
 (128, "ingredient", "quote", ("“There is no secret ingredient.”", "KUNG FU PANDA, 2008")),
 (133, "sixteen", "typecenter", "16 YEARS LATER"),
 (136, "color", "under", "AS QUOTED IN SOME REPORTS"),
 (137, "monsters", "under", "MONSTERS VS. ALIENS  ·  MARCH 2009  ·  THE FIRST IN 3D"),
 (140, "china", "typecenter", "BET 2: CHINA"),
 (141, "oriental", "under", "ORIENTAL DREAMWORKS  ·  SHANGHAI, 2012"),
 (143, "tv|internet", "typecenter", "BET 3: TV AND THE INTERNET"),
 (151, "illumination", "nameplate", ("CHRIS MELEDANDRI", "FOUNDER, ILLUMINATION")),
 (156, "blue|sky", "list", ("DISNEY", "PIXAR", "ILLUMINATION", "BLUE SKY")),
 (158, "public", "list", ("A PUBLIC COMPANY", "NO THEME PARKS", "NO TOY EMPIRE", "NO TV NETWORK")),
 (163, "fox", "under", "20TH CENTURY FOX DISTRIBUTES FROM 2013"),
 (166, 0.0, "badge", "TUE 26 NOV 2013"),
 (166, "obama", "under", "PHOTO: OBAMA AND KATZENBERG AT THE WHITE HOUSE, 2014  ·  NO FREE PHOTO OF THE VISIT"),
 (168, "exports", "quote", ("“Entertainment is one of America's biggest exports.”","PRESIDENT OBAMA AT DREAMWORKS  ·  26 NOV 2013")),
 (173, "third", "list", ("1. DISNEY", "2. ILLUMINATION", "3. DREAMWORKS")),
 (179, "hasbro", "under", "HASBRO MERGER TALKS  ·  NOVEMBER 2014  ·  NO DEAL"),
 (183, "revenge", "typecenter_red", "PDI: CLOSED"),
 (184, 0.0, "badge", "TUE 26 APR 2016"),
 (187, "thursday", "under", "ANNOUNCED THU 28 APR 2016  ·  CLOSED 22 AUG 2016"),
 (189, "consultant", "under", "ANNOUNCED TO OVERSEE DREAMWORKS  ·  BECAME A CONSULTANT"),
 (192, "pixar", "list", ("PIXAR  ·  2006", "MARVEL  ·  2009", "LUCASFILM  ·  2012", "MOST OF FOX  ·  2019")),
 (195, "grudge", "typecenter", "NOT BAD FOR A GRUDGE."),
 (199, "april", "under", "LAUNCHED 6 APR 2020  ·  SHUT DOWN 1 DEC 2020"),
 (206, 0.2, "list", ("3 APR 1994  ·  NEVADA", "24 AUG 1994  ·  RESIGNATION", "12 OCT 1994  ·  A NEW STUDIO")),
 (207, 0.2, "list", ("$500M  ·  A BET", "~$250M  ·  A SETTLEMENT", "$3.8B  ·  A SALE")),
 (210, 0.3, "listL", ("THE ANT RACE,", "THE FIRST OSCAR,", "OR ONE EMPTY CHAIR?")),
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
        if t - t0 < BA.STAMP_LEN: c.alpha_composite(BA.stamp_frame(t - t0, BP.LABEL["dw29"]))
    elif kind == "hookleft":                                   # frame-1 hook text in thumbnail blocks, left, off the face
        f = L.font(COND, 132); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for i, s in enumerate(a):
            y = H / 2 - 130 + i * 180; w = f.getlength(s)
            d.rectangle((80, y - 82, 80 + w + 56, y + 82), fill=((0, 0, 0, 230) if i == 0 else (255, 204, 0, 255)))
            d.text((108, y), s, font=f, fill=(BONE + (255,)) if i == 0 else (10, 10, 10, 255), anchor="lm")
        c.alpha_composite(lay)
    elif kind == "subpop":                                     # the File Keeper case tab (no ask: the spoken mid ask does that)
        if t - t0 < BA.PILL_LEN: c.alpha_composite(BA.chip_frame(t - t0, BP.LABEL["dw29"]), (0, BP.PILL_Y))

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
CAPFIX = {'Far-kwahd': 'Farquaad', 'Farquad': 'Farquaad', 'Styg': 'Steig', 'Stig': 'Steig', 'Kwib-ee': 'Quibi', 'Quibie': 'Quibi', 'Kwibi': 'Quibi', 'Mel-eh-dan-dree': 'Meledandri', 'Meladandri': 'Meledandri', 'Katzenburg': 'Katzenberg', 'Geffin': 'Geffen', 'Ants': 'Antz', 'Awesomeness T V': 'AwesomenessTV', 'Lassiter': 'Lasseter', 'Eisener': 'Eisner', 'Ice-ner': 'Eisner', 'Wall-E': 'WALL-E', 'Farbwad': 'Farquaad', 'Farkwad': 'Farquaad'}
def capfix(i, w):
    m = re.match(r"^(.*?)([.,?!;:]*)$", w); core, pun = m.group(1), m.group(2)
    if (i, w) in CAPFIX: return CAPFIX[(i, w)]
    if (i, core) in CAPFIX: r = CAPFIX[(i, core)]; return r + pun if r else ""
    if core in CAPFIX: return CAPFIX[core] + pun
    return w
CAP_Y, CAP_F = 996, None
CAPSTYLE = os.environ.get("LH_CAPSTYLE", "A")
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
    music("Eternity.mp3", 0.0, tl(3), -12); music("Marty Gots a Plan.mp3", tl(3), tl(28), -18)
    music("Inspired.mp3", tl(28), tl(49), -19); music("Late Night Radio.mp3", tl(49), tl(63), -19); music("Dream Culture.mp3", tl(63), tl(71), -19)
    music("Son Of A Rocket.mp3", tl(71), tl(91), -19); music("Overcast.mp3", tl(91), tl(98), -19); music("Vibing Over Venus.mp3", tl(98), tl(108), -18)
    music("Marty Gots a Plan.mp3", tl(108), tl(121), -19); music("Inspired.mp3", tl(121), tl(134), -19); music("Daily Beetle.mp3", tl(134), tl(150), -19)
    music("Overcast.mp3", tl(150), tl(165), -19); music("Eternity.mp3", tl(165), tl(174), -19); music("Industrial Cinematic.mp3", tl(174), tl(184), -18)
    music("Stay the Course.mp3", tl(184), tl(196), -18); music("Wallpaper.mp3", tl(196), tl(205), -19); music("Promises to Keep.mp3", tl(205), DUR, -17)
    loop("roomtone_dark_cinematic", 0.0, tl(10), -30)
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
    EV = [(1, 0.0, 'clock_tick_single', -20), (3, 'down', 'hit_big_cinematic_impact', -16), (8, 'billion', 'hit_cinematic_deep_impact', -16), (10, 0.0, 'clock_tick_single', -20), (20, 'no', 'hit_short_bass', -17), (25, 0.0, 'paper_slide', -22), (32, 0.0, 'clock_tick_single', -20), (35, 'five', 'hit_short_bass', -18), (46, 'sued', 'metal_hammer_hit', -19), (48, 'two', 'hit_cinematic_deep_impact', -17), (60, 'october', 'whoosh_fast_transition', -20), (68, 'flop', 'hit_short_bass', -18), (89, 'shrek', 'hit_big_cinematic_impact', -15), (94, 'sinks', 'sweep_terror_darkness', -25), (99, 'hundred', 'hit_short_bass', -18), (103, 'three', 'hit_cinematic_deep_impact', -17), (111, 'eight', 'hit_short_bass', -18), (120, 'nine', 'hit_cinematic_deep_impact', -17), (161, 'eighty', 'hit_short_bass', -18), (172, 'billion', 'hit_short_bass', -18), (176, 'hard', 'sweep_terror_darkness', -25), (181, 'five', 'hit_cinematic_deep_impact', -16), (183, 'shut', 'metal_hammer_hit', -18), (184, 0.0, 'clock_tick_single', -20), (186, 'billion', 'hit_big_cinematic_impact', -15), (200, 'shutting', 'hit_short_bass', -18), (211, -0.55, 'metal_hammer_hit', -16)]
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
    name = name or "TheLastHours_29_DreamWorks_Disney_Said_No.mp4"
    with open(B + SEGP + "list.txt", "w") as f:
        for i in range(n): f.write(f"file '{SEGP}{i}.mp4'\n")
    os.makedirs("F:/LastHours_exports", exist_ok=True); out = "F:/LastHours_exports/" + name
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", B + SEGP + "list.txt", "-i", B + "mix.wav", "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", out], check=True); print(out)

CH = [(0, 'Easter Sunday, 1994'), (10, 'Disney says no'), (28, 'DreamWorks SKG'), (41, 'The lawsuit'), (49, "Antz vs. A Bug's Life"), (63, 'Prince of Egypt and El Dorado'), (71, 'Shrek'), (91, 'The wobble'), (98, 'Shrek 2 and the IPO'), (108, 'The 8% problem'), (121, 'Bee Movie, Panda, Dragon'), (134, "Katzenberg's bets"), (150, 'The market changes'), (165, 'Obama at DreamWorks'), (174, 'The crash'), (184, 'Comcast: $3.8 billion'), (196, 'After'), (205, 'What the files can tell you')]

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

