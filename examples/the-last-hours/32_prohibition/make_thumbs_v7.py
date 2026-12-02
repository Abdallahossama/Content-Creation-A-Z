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
import random
def mug_img(h):
    S=3; w0,h0=340,400; W0,H0=w0*S,h0*S; L=lambda:Image.new("L",(W0,H0),0); q=lambda *v:tuple(int(k*S) for k in v)
    out=Image.new("RGBA",(W0,H0),(0,0,0,0))
    hm=L(); d=ImageDraw.Draw(hm); d.rounded_rectangle(q(200,135,322,325),46*S,fill=255); d.rounded_rectangle(q(200,172,286,288),26*S,fill=0)
    xs=np.linspace(0,1,W0); ys=np.linspace(0,1,H0)[:,None]
    def fill(mask,rgb): 
        im=Image.fromarray(np.clip(rgb,0,255).astype(np.uint8)); im.putalpha(mask); out.alpha_composite(im)
    sh=.82+.28*np.cos((xs-.75)*20); fill(hm,np.stack([np.tile(c_*sh,(H0,1)) for c_ in (232,205,150)],2))
    gm=L(); ImageDraw.Draw(gm).polygon(q(42,90,262,90)+q(250,372,54,372),fill=255); ImageDraw.Draw(gm).rounded_rectangle(q(50,350,254,394),18*S,fill=255)
    lx=np.clip((xs*w0-42)/220,0,1); g=.70+.42*np.sin(lx*np.pi); fill(gm,np.stack([np.tile(c_*g,(H0,1)) for c_ in (238,214,165)],2))
    bm=L(); ImageDraw.Draw(bm).polygon(q(58,100,246,100)+q(236,352,68,352),fill=255)
    facet=1+.10*np.sign(np.sin(lx*np.pi*5))*np.abs(np.sin(lx*np.pi*5))**.5; gg=(.62+.48*np.sin(lx*np.pi))*facet; v=1.08-.42*ys
    fill(bm,np.stack([np.tile(c_*gg,(H0,1))*(v if i else v**.5) for i,c_ in enumerate((255,172,26))],2))
    d=ImageDraw.Draw(out); random.seed(4)
    for _ in range(46):
        x=random.uniform(78,226); y=random.uniform(130,340); r=random.uniform(1.6,4); d.ellipse(q(x-r,y-r,x+r,y+r),outline=(255,236,160,210),width=S)
    hl=Image.new("RGBA",out.size,(0,0,0,0)); e=ImageDraw.Draw(hl)
    e.rounded_rectangle(q(74,120,92,330),9*S,fill=(255,255,255,150)); e.rounded_rectangle(q(100,130,106,310),3*S,fill=(255,255,255,90)); e.rounded_rectangle(q(224,130,230,320),3*S,fill=(255,255,255,80))
    out.alpha_composite(hl.filter(ImageFilter.GaussianBlur(2*S)))
    fm=L(); f=ImageDraw.Draw(fm)
    for x,y,r in ((56,92,30),(92,70,36),(136,58,42),(182,62,40),(222,76,34),(252,96,24),(110,96,34),(160,98,36),(206,102,30),(66,122,20),(84,140,13),(240,124,15)): f.ellipse(q(x-r,y-r,x+r,y+r),fill=255)
    inn=np.asarray(fm.filter(ImageFilter.GaussianBlur(13*S))).astype(float)/255; b=np.clip(.70+.34*inn+.10*(0.3-ys),0,1.02); fill(fm,np.stack([c_*b for c_ in (255,250,236)],2))
    out=out.resize((int(w0*h/h0),h),Image.LANCZOS); p=26; big=Image.new("RGBA",(out.width+2*p,h+2*p),(0,0,0,0)); big.alpha_composite(out,(p,p)); a=big.split()[3]
    ed=Image.new("RGBA",big.size,(18,9,6,255)); ed.putalpha(a.filter(ImageFilter.MaxFilter(11))); gl=Image.new("RGBA",big.size,(255,190,60,0)); gl.putalpha(a.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(9)))
    gl.alpha_composite(ed); gl.alpha_composite(big); return gl
def words2(c,a,b,mx,my,mh):
    lay=Image.new("RGBA",(W,H),(0,0,0,0)); g=ImageDraw.Draw(lay)
    for yy in range(470,H): g.line((0,yy,W,yy),fill=(5,3,10,int(225*min(1,(yy-470)/130))))
    c.alpha_composite(lay); m=mug_img(mh); c.alpha_composite(m,(int(mx-m.width/2),my)); d=ImageDraw.Draw(c); sz=150
    while True:
        f=ImageFont.truetype(LG,sz); w=f.getlength(a+" ")+f.getlength(b)
        if w<1170: break
        sz-=4
    x=(W-w)/2
    for t,col in ((a+" ",(255,255,255)),(b,(255,205,40))): d.text((x,642),t,font=f,fill=col,anchor="lm",stroke_width=12,stroke_fill=(10,6,12)); x+=f.getlength(t)
if __name__=="__main__":
    res=[]; city=glob.glob(H_+"media/C4_*")[0]
    for nm,pose,sd,face,a,b in (("PR7_A","master",81,"capone29","THEY BANNED","BEER"),("PR7_B","master",82,"capone_smile","BEER BAN.","HIS EMPIRE.")):
        c=O3.city_sky(city,(20,6,10),(120,40,20),seed=sd,bright=.8); flag(c); O3.explosion(c,sd,big=560)
        man(c,face,690,250,5,tint=(1.0,.9,.77) if face=="capone_smile" else (1.12,1.0,.86))
        S_=3; lay=Image.new("RGBA",(W,H),(0,0,0,0))
        man(c,"glass",600,1065,10,tint=(1,1,1)) if False else None
        p3=Image.open("pour4.png").convert("RGBA"); p3=p3.resize((int(p3.width*520/p3.height),520),Image.LANCZOS); X=1272-p3.width
        sh=Image.new("RGBA",(W,H),(0,0,0,0)); al=Image.new("L",(W,H),0); al.paste(p3.split()[3],(X,96)); sh=Image.new("RGBA",(W,H),(15,5,5,255)); sh.putalpha(al.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(6))); c.alpha_composite(sh); c.alpha_composite(p3,(X,96)); stamp(c,1152,140,s=36,rot=-8)
        O.noah(c,pose,590); words2(c,a,b,*((1118,418,276) if nm.endswith('A') else (176,448,246))); p=OUT+nm+".jpg"; O.save(c,p); res.append(p)
    S=Image.new("RGB",(1280,560),(20,20,20))
    for i,p in enumerate(res): S.paste(Image.open(p).resize((640,360)),(i*640,0)); S.paste(Image.open(p).resize((320,180)),(i*330,370))
    S.save(OUT+"_sheet_v7.jpg",quality=90)
