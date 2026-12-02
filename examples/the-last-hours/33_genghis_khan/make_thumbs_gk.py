import sys,math
sys.path.insert(0,"D:/why habibi/_newchannel/_rethumb_nov27")
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import make_omar as O, make_omar2 as O2, make_omar3 as O3
W,H=1280,720; R="D:/why habibi/_newchannel/33_genghis_khan/"; OUT=R+"export/thumbnails/"; LG="F:/thumbkit/fonts/LuckiestGuy-Regular.ttf"
def clean(n,lo=90):
    im=Image.open(R+"thumbs/"+n+".png").convert("RGBA"); r,g,b,a=im.split(); a=a.point(lambda v:max(0,min(255,int((v-lo)*2.2)))); im=Image.merge("RGBA",(r,g,b,a)); return im.crop(a.point(lambda v:255 if v>60 else 0).getbbox())
def put(c,n,h,x,top,flip=False,sat=1.2,con=1.2,bri=1.0,lo=90,crop=None):
    im=clean(n,lo)
    if crop: im=im.crop(tuple(int(v*(im.width if i%2==0 else im.height)) for i,v in enumerate(crop)))
    if flip: im=im.transpose(Image.FLIP_LEFT_RIGHT)
    im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS); a=im.split()[3]; rgb=ImageEnhance.Brightness(ImageEnhance.Contrast(ImageEnhance.Color(im.convert("RGB")).enhance(sat)).enhance(con)).enhance(bri).filter(ImageFilter.UnsharpMask(2,110,2)); im=Image.merge("RGBA",(*rgb.split(),a))
    X=int(x-im.width/2); al=Image.new("L",(W,H),0); al.paste(a,(X,top)); gl=Image.new("RGBA",(W,H),(255,140,40,255)); gl.putalpha(al.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.85))); sh=Image.new("RGBA",(W,H),(15,6,4,255)); sh.putalpha(al.filter(ImageFilter.MaxFilter(7)))
    c.alpha_composite(gl); c.alpha_composite(sh); L=Image.new("RGBA",(W,H),(0,0,0,0)); L.paste(im,(X,top)); c.alpha_composite(L)
def words(c,a,b):
    lay=Image.new("RGBA",(W,H),(0,0,0,0)); g=ImageDraw.Draw(lay)
    for yy in range(470,H): g.line((0,yy,W,yy),fill=(5,3,10,int(225*min(1,(yy-470)/130))))
    c.alpha_composite(lay); d=ImageDraw.Draw(c); sz=150
    while True:
        f=ImageFont.truetype(LG,sz); w=f.getlength(a+" ")+f.getlength(b)
        if w<1170: break
        sz-=3
    x=(W-w)/2
    for t,col in ((a+" ",(255,255,255)),(b,(255,205,40))): d.text((x,640),t,font=f,fill=col,anchor="lm",stroke_width=12,stroke_fill=(10,6,12)); x+=f.getlength(t)
res=[]
for nm,sd,right,a,b in (("GK3_A",91,"riders","YOU ROBBED","WHO?!"),("GK3_B",92,"statue","HERO OR","MONSTER?")):
    c=O3.city_sky(R+"media/G5.jpg",(60,10,10),(235,110,30),horizon=.55,fy=.75,stars=False,seed=sd,bright=.75); O3.explosion(c,sd,big=600)
    put(c,"khan3",700,225,15,sat=1.0,con=1.05,bri=1.0,lo=20)
    if right=="riders": put(c,"riders",440,1040,125,sat=1.15,con=1.15,lo=60)
    else: put(c,"statue",560,1065,20,sat=.5,con=1.3,bri=1.05)
    O.noah(c,"master",590); words(c,a,b); p=OUT+nm+".jpg"; O.save(c,p); res.append(p)
S=Image.new("RGB",(1280,560),(20,20,20))
for i,p in enumerate(res): S.paste(Image.open(p).resize((640,360)),(i*640,0)); S.paste(Image.open(p).resize((320,180)),(i*330,370))
S.save(OUT+"_sheet.jpg",quality=90)
