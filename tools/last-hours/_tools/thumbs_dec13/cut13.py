"""F:/thumbkit/venv/Scripts/python.exe cut13.py   rembg cut-outs for files 34-36 into _rethumb_dec6/media"""
import os, glob
os.environ["U2NET_HOME"] = "F:/thumbkit/u2net"
from rembg import remove, new_session
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
N = "D:/why habibi/_newchannel/"; M = N + "_rethumb_dec6/media/"; B, L, F = N + "34_whitey_bulger/media/", N + "35_bin_laden_house/media/", N + "36_edmund_fitzgerald/media/"
J = {"wb11": (B + "A3_", (0, 0, 1, 1), "u2net_human_seg"), "wb59": (B + "A1_", (.5, 0, 1, 1), "u2net_human_seg"), "obl": (L + "B2_", (.585, .085, .895, .385), "u2net_human_seg"),
     "fz": (F + "A1_", (0, 0, 1, 1), "isnet-general-use"), "fzbow": (F + "A2_", (0, 0, 1, 1), "isnet-general-use"), "house": (L + "H8_", (0, 0, 1, 1), "isnet-general-use"), "boat": (F + "H1_", (0, 0, 1, 1), "isnet-general-use")}
for n, (p, c, m) in J.items():
    im = Image.open(glob.glob(p + "*")[0]).convert("RGB"); w, h = im.size; im = im.crop((int(w * c[0]), int(h * c[1]), int(w * c[2]), int(h * c[3])))
    if im.height < 900: im = im.resize((int(im.width * 900 / im.height), 900), Image.LANCZOS)
    im.thumbnail((2200, 2200)); im.save(M + "src_" + n + ".png"); remove(im, session=new_session(m)).save(M + "cut_" + n + ".png"); print(n, im.size, flush=True)
