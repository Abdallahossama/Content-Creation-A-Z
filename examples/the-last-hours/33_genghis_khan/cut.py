import os; os.environ["U2NET_HOME"]="F:/thumbkit/u2net"
from rembg import remove,new_session
from PIL import Image
s=new_session("isnet-general-use")
for n,o in (("G1","khan"),("G3","riders"),("G2","statue")):
    im=Image.open(f"../media/{n}.jpg").convert("RGB")
    if n=="G2": w,h=im.size; im=im.crop((int(w*.28),0,int(w*.72),int(h*.69)))
    im.thumbnail((1500,1500)); im.save(o+"_src.png"); remove(im,session=s).save(o+".png"); print(o)
