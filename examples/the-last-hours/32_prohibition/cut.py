import sys, glob
from rembg import remove, new_session
from PIL import Image
s = new_session("u2net")
for rid, out in [("B21", "capone"), ("B29", "volstead"), ("B37", "izzy"), ("B27", "ness"), ("B16", "capone29"), ("B33", "sunday")]:
    p = glob.glob(f"D:/why habibi/_newchannel/32_prohibition/media/{rid}_*")[0]
    im = Image.open(p).convert("RGB"); im.thumbnail((1600, 1600))
    o = remove(im, session=s); o.save(out + ".png"); print(out, o.size, flush=True)
