"""v2 (owner 2 Dec): keep Noah + fireball; one FAMOUS face (Capone, huge, left) + one instant prop (drawn beer mug + ban sign / barrel pour)."""
import sys, glob, math
sys.path.insert(0, "D:/why habibi/_newchannel/_rethumb_nov27")
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import make_omar as O, make_omar3 as O3
H_="D:/why habibi/_newchannel/32_prohibition/"; T=H_+"thumbs/"; OUT=H_+"export/thumbnails/"; LG="F:/thumbkit/fonts/LuckiestGuy-Regular.ttf"
W,H=1280,720
def man(c,name,h,x,top,flip=False,tint=(1.1,.97,.82)):
    im=Image.open(T+name+".png").convert("RGBA"); im=im.crop(im.split()[3].point(lambda v:255 if v>60 else 0).getbbox())
    if flip: im=im.transpose(Image.FLIP_LEFT_RIGHT)
    im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS); a=im.split()[3]; g=ImageEnhance.Contrast(im.convert("L")).enhance(1.25)
    im=Image.merge("RGBA",[g.point(lambda v,k=k:min(255,int(v*k))) for k in tint]+[a])
    glow=Image.new("RGBA",(im.width+120,im.height+120),(255,150,40,0)); m=Image.new("L",glow.size,0); m.paste(a,(60,60)); glow.putalpha(m.filter(ImageFilter.GaussianBlur(22)).point(lambda v:int(v*.9)))
    X=int(x-im.width/2); lay=Image.new("RGBA",(W,H),(0,0,0,0)); lay.paste(glow,(X-60,top-60)); lay2=Image.new("RGBA",(W,H),(0,0,0,0)); lay2.paste(im,(X,top))
    c.alpha_composite(lay); c.alpha_composite(lay2)
def mug(c,x,y,s):
    S=3; im=Image.new("RGBA",(420*S,480*S),(0,0,0,0)); d=ImageDraw.Draw(im); q=lambda *v:tuple(int(k*S) for k in v)
    d.arc(q(240,150,400,380),-90,90,fill=(255,236,190,255),width=34*S)
    d.rounded_rectangle(q(50,90,300,450),30*S,fill=(255,240,205,255))
    for yy in range(110,430): k=(yy-110)/320; d.rectangle(q(70,yy,280,yy+1),fill=(255,int(190-60*k),int(40-20*k),255))
    for xx in (95,150,205,250): d.rounded_rectangle(q(xx,170,xx+14,410),7*S,fill=(255,225,120,130))
    for px,py,r in ((70,95,48),(125,72,56),(185,66,60),(245,78,54),(290,100,42),(150,110,50),(220,112,50)): d.ellipse(q(px-r,py-r,px+r,py+r),fill=(255,252,240,255))
    im=im.resize((int(420*s),int(480*s)),Image.LANCZOS); gl=Image.new("RGBA",im.size,(255,170,40,0)); gl.putalpha(im.split()[3].filter(ImageFilter.GaussianBlur(16))); c.alpha_composite(gl,(x,y)); c.alpha_composite(im,(x,y))
    b=Image.new("RGBA",(900,900),(0,0,0,0)); e=ImageDraw.Draw(b)
    for wd,col in ((118,(255,255,255,255)),(90,(225,20,25,255))):
        o=(118-wd)//2; e.ellipse((30+o,30+o,870-o,870-o),outline=col,width=wd); r=360; e.line((450-r*.7,450-r*.7,450+r*.7,450+r*.7),fill=col,width=wd)
    z=int(470*s); b=b.resize((z,z),Image.LANCZOS); c.alpha_composite(b,(x+int(-45*s),y+int(15*s)))
def words(c,a,b):
    lay=Image.new("RGBA",(W,H),(0,0,0,0)); g=ImageDraw.Draw(lay)
    for yy in range(470,H): g.line((0,yy,W,yy),fill=(5,3,10,int(225*min(1,(yy-470)/130))))
    c.alpha_composite(lay); d=ImageDraw.Draw(c); sz=150
    while True:
        f=ImageFont.truetype(LG,sz); w=f.getlength(a+" ")+f.getlength(b)
        if w<1170: break
        sz-=4
    x=(W-w)/2
    for t,col in ((a+" ",(255,255,255)),(b,(255,205,40))): d.text((x,632),t,font=f,fill=col,anchor="lm",stroke_width=12,stroke_fill=(10,6,12)); x+=f.getlength(t)
res=[]; city=glob.glob(H_+"media/C4_*")[0]
for nm,pose,sd,face,prop,a,b in (("PR2_A","shock_s7",71,"capone29","mug","THEY BANNED","BEER"),("PR2_B","master",72,"capone_smile","mug","BAN BEER.","GET HIM."),("PR2_C","shock_s7",73,"capone29","pour","13 YEARS.","NO BEER.")):
    c=O3.city_sky(city,(20,6,10),(120,40,20),seed=sd,bright=.8); O3.explosion(c,sd)
    man(c,face,600,235,20)
    if prop=="mug": mug(c,870,30,1.02)
    else: man(c,"pour",560,1010,30)
    O.noah(c,pose,640); words(c,a,b); p=OUT+nm+".jpg"; O.save(c,p); res.append(p)
S=Image.new("RGB",(1280,1080),(20,20,20))
for i,p in enumerate(res): S.paste(Image.open(p).resize((640,360)),((i%2)*640,(i//2)*360)); S.paste(Image.open(p).resize((320,180)),(i*330,760))
S.save(OUT+"_sheet_v2.jpg",quality=90)
