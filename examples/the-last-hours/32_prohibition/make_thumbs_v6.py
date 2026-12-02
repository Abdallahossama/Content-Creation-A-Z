"""v3: Capone bigger/clear, waving US flag in the sky, real beer glass (clip frame) + small rubber stamp instead of the ban icon."""
import sys,glob,math
sys.path.insert(0,"D:/why habibi/_newchannel/_rethumb_nov27")
src=open("make_thumbs_v2.py",encoding="utf-8").read().split("res=[]; city=")[0]; exec(src)
import numpy as np
def flag(c):
    w,h=2800,1520; f=Image.new("RGB",(w,h)); d=ImageDraw.Draw(f)
    for i in range(13): d.rectangle((0,i*h/13,w,(i+1)*h/13),fill=(200,30,45) if i%2==0 else (245,245,245))
    cw,ch=int(w*.4),int(h*7/13); d.rectangle((0,0,cw,ch),fill=(25,40,110))
    for r in range(9):
        for k in range(6 if r%2==0 else 5):
            x=cw*(k*2+(1 if r%2==0 else 2))/12; y=ch*(r+1)/10
            d.polygon([(x+(34 if q%2==0 else 14)*math.sin(q*math.pi/5),y-(34 if q%2==0 else 14)*math.cos(q*math.pi/5)) for q in range(10)],fill="white")
    a=np.asarray(f); o=np.zeros_like(a)
    for x in range(w):
        p=math.sin(x/300); o[:,x]=np.clip(np.roll(a[:,x],int(32*p),0)*(.78+.22*math.cos(x/300)),0,255)
    f=Image.fromarray(o).crop((80,60,w-80,h-60)).resize((W,H),Image.LANCZOS).convert("RGBA"); m=Image.new("L",(W,H),0); g=ImageDraw.Draw(m)
    for y in range(H): g.line((0,y,W,y),fill=int(215*max(0,1-max(0,y-380)/260)))
    f.putalpha(m); c.alpha_composite(f)
def glass(c):
    im=Image.open(H_+"media/E6_zframe.png").convert("RGB"); im=im.resize((int(im.width*560/im.height),560)); a=np.asarray(im.convert("HSV")).astype(int)
    return im
def stamp(c,x,y,t="BANNED",s=74,rot=-12):
    f=ImageFont.truetype("F:/thumbkit/fonts/Montserrat-Black.ttf",s); w=int(f.getlength(t)); im=Image.new("RGBA",(w+70,s+62),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((4,4,w+65,s+57),14,fill=(255,250,240,235),outline=(205,20,25,255),width=8); d.text(((w+70)/2,(s+62)/2),t,font=f,fill=(205,20,25,255),anchor="mm")
    im=im.rotate(-rot,Image.BICUBIC,expand=True); c.alpha_composite(im,(int(x-im.width/2),int(y-im.height/2)))
if __name__=="__main__":
    res=[]; city=glob.glob(H_+"media/C4_*")[0]
    for nm,pose,sd,face,a,b in (("PR6_A","master",81,"capone29","THEY BANNED","BEER"),("PR5_B","master",82,"capone_smile","BEER BAN.","HIS EMPIRE.")):
        c=O3.city_sky(city,(20,6,10),(120,40,20),seed=sd,bright=.8); flag(c); O3.explosion(c,sd,big=560)
        man(c,face,690,250,5,tint=(1.0,.9,.77) if face=="capone_smile" else (1.12,1.0,.86))
        S_=3; lay=Image.new("RGBA",(W,H),(0,0,0,0))
        man(c,"glass",600,1065,10,tint=(1,1,1)) if False else None
        p3=Image.open("pour4.png").convert("RGBA"); p3=p3.resize((int(p3.width*520/p3.height),520),Image.LANCZOS); X=1272-p3.width
        sh=Image.new("RGBA",(W,H),(0,0,0,0)); al=Image.new("L",(W,H),0); al.paste(p3.split()[3],(X,96)); sh=Image.new("RGBA",(W,H),(15,5,5,255)); sh.putalpha(al.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(6))); c.alpha_composite(sh); c.alpha_composite(p3,(X,96)); stamp(c,1152,140,s=36,rot=-8)
        O.noah(c,pose,590); words(c,a,b); p=OUT+nm+".jpg"; O.save(c,p); res.append(p)
    S=Image.new("RGB",(1280,560),(20,20,20))
    for i,p in enumerate(res): S.paste(Image.open(p).resize((640,360)),(i*640,0)); S.paste(Image.open(p).resize((320,180)),(i*330,370))
    S.save(OUT+"_sheet_v6.jpg",quality=90)
