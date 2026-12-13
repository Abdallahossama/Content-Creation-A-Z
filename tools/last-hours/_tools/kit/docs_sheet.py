# docs_sheet.py <episode root> <render module> <out.jpg>: big stills of every report-page shot near its end (look at these BEFORE rendering)
import sys, os, importlib
root, mod, out = sys.argv[1:4]; os.chdir(root); sys.path[:0]=[root, "D:/why habibi/_newchannel/_tools", "D:/why habibi/_newchannel/_tools/kit"]
R = importlib.import_module(mod); R.prep()
from PIL import Image
ts=[]
for i,(k,(kind,a)) in enumerate(R.SHOTS):
    t0=R.SHOT_T[i]; t1=R.SHOT_T[i+1] if i+1<len(R.SHOTS) else R.DUR
    if kind=="doc": ts.append(max(t0, t1-0.35))
    if kind=="kbp" and a["rid"] in ("E1p1","R0","R1","N1","N0"): ts.append((t0+t1)/2)
im=[R.frame(t).convert("RGB").resize((640,360)) for t in ts]
S=Image.new("RGB",(640*4,360*((len(im)+3)//4)))
for i,x in enumerate(im): S.paste(x,((i%4)*640,(i//4)*360))
S.save(out,quality=88); print([round(t,1) for t in ts])
