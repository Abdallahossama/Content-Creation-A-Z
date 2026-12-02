import sys,math,random
src=open("make_thumbs_gk.py",encoding="utf-8").read().split("res=[]")[0]; exec(src)
import numpy as np
from PIL import ImageChops
def shocked():
    im=Image.open("D:/why habibi/_newchannel/brand/avatar/cut/shock_s5.png").convert("RGBA"); w,h=im.size; a=np.asarray(im).copy(); P=46
    out=np.zeros((h,w+P,4),np.uint8); out[:,:w]=a; col=a[:,w-3,3]>120
    segs=[];s=None
    for y in range(h+1):
        on=y<h and col[y]
        if on and s is None: s=y
        if not on and s is not None: segs.append((s,y)); s=None
    y1,y2=segs[0]; print("segs",segs)
    cy=(y1+y2)/2; ry=(y2-y1)/2
    for x in range(P):
        k=x/P; e=math.sqrt(max(0,1-k**2)); cc=cy+k*ry*.30
        for y in range(int(cc-ry*e),int(cc+ry*e)+1):
            sy=int(min(y2-3,max(y1+2,cy+(y-cc)/max(e,.05))))
            if 0<=y<h: out[y,w+x]=a[sy,w-4]; out[y,w+x,3]=255
    # coat continues to the edge: extend with its own last column and fade
    for s0,e0 in segs[1:]:
        for x in range(P): out[s0+int(x*.6):e0,w+x]=a[s0:e0-int(x*.6),w-3] if e0-int(x*.6)>s0 else out[s0+int(x*.6):e0,w+x]
    Q=10; o2=np.zeros((h+Q,w+P,4),np.uint8); o2[Q:]=out; xs=np.where(out[1,:,3]>120)[0]; x0,x1=xs.min(),xs.max(); mx=(x0+x1)/2; rx=(x1-x0)/2
    for x in range(x0,x1+1):
        t_=int(Q*math.sqrt(max(0,1-((x-mx)/rx)**2))*.8)
        for k in range(t_): o2[Q-1-k,x]=(16,12,16,255)
    out=o2
    r=Image.fromarray(out); rim=r.split()[3].filter(ImageFilter.GaussianBlur(.8)); r.putalpha(rim); r=r.resize((r.width*2,r.height*2),Image.LANCZOS); r.save(O.C+"noah_scared_full.png"); return r
shocked()
def river(c,seed,cutoff=None):
    w=ImageEnhance.Contrast(Image.open("w16b.png").convert("L")).enhance(1.5); a=np.asarray(w).astype(float); lo,hi=np.percentile(a,4),np.percentile(a,98); a=np.clip((a-lo)/(hi-lo),0,1); hh,ww=a.shape
    top=285; yy,xx=np.mgrid[0:H,0:W].astype(float); d=np.clip((yy-top)/(H-top),.004,1); z=.30/(d+.12)
    u=((xx-640)*z*1.35+ww/2+60*np.sin(z*3))%(2*ww); u=np.where(u>=ww,2*ww-1-u,u); v=(z*620)%(2*hh); v=np.where(v>=hh,2*hh-1-v,v)
    t=a[np.clip(v,0,hh-1).astype(int),np.clip(u,0,ww-1).astype(int)]; t=np.asarray(Image.fromarray((t*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.1))).astype(float)/255
    t3=t[...,None]; dark=np.array([48,0,4.]); mid=np.array([168,3,12.]); brt=np.array([245,55,48.]); col=np.where(t3<.5,dark+(mid-dark)*t3*2,mid+(brt-mid)*(t3-.5)*2*.8)
    g=np.exp(-((xx-640)/(260+380*d))**2)*(1-d)**1.4; col=col+np.array([255,130,40])*(g*(.35+.5*t))[...,None]*.7; col*=(1.05-.25*d)[...,None]
    edge=top+7*np.sin(xx/64)+4*np.sin(xx/19); m=np.clip((yy-(edge if cutoff is None else cutoff+6*np.sin(xx/38)))/14,0,1); im=Image.fromarray(np.clip(col,0,255).astype(np.uint8)); im.putalpha(Image.fromarray((m*255).astype(np.uint8))); c.alpha_composite(im)
def skyline(c,seed):
    S=2; L=Image.new("RGBA",(W*S,H*S),(0,0,0,0)); d=ImageDraw.Draw(L); random.seed(seed); col=(28,8,8,255); y0=310
    for x,w,h in [(i,random.randint(34,80),random.randint(40,95)) for i in range(370,1280,44)]:
        d.rectangle([x*S,(y0-h)*S,(x+w)*S,y0*S],fill=col)
        if random.random()<.4: d.pieslice([x*S,(y0-h-w*.55)*S,(x+w)*S,(y0-h+w*.55)*S],180,360,fill=col)
    for x,h in ((430,190),(800,215),(1235,175)):
        d.rectangle([(x-8)*S,(y0-h)*S,(x+8)*S,y0*S],fill=col); d.rectangle([(x-13)*S,(y0-h*.8)*S,(x+13)*S,(y0-h*.76)*S],fill=col); d.polygon([((x-9)*S,(y0-h)*S),((x+9)*S,(y0-h)*S),(x*S,(y0-h-34)*S)],fill=col)
    c.alpha_composite(L.resize((W,H),Image.LANCZOS))
def army(c):
    random.seed(8)
    def one(n,h,x,top,flip,bri,haze):
        im=Image.open(n+".png").convert("RGBA"); im=im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im; im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS); a=im.split()[3].point(lambda v:max(0,min(255,(v-60)*2)))
        rgb=ImageEnhance.Brightness(ImageEnhance.Contrast(im.convert("RGB")).enhance(1.15)).enhance(bri); rgb=Image.blend(rgb,Image.new("RGB",im.size,(120,30,14)),haze)
        L=Image.new("RGBA",(W,H),(0,0,0,0)); X=int(x-im.width/2); al=Image.new("L",(W,H),0); al.paste(a,(X,top)); ed=Image.new("RGBA",(W,H),(18,6,4,255)); ed.putalpha(al.filter(ImageFilter.MaxFilter(5))); c.alpha_composite(ed); im=rgb.convert("RGBA"); im.putalpha(a); L.paste(im,(X,top)); c.alpha_composite(L)
    for k,x in enumerate(range(392,1300,62)): one("w1" if k%2 else "w2",130+random.randint(-8,12),x+random.randint(-8,8),232+random.randint(-6,10),k%3==0,.55,.42)
    for k,x in enumerate((400,470,795,880,985,1090,1185,1270)): one("w2" if k%2 else "w1",205+random.randint(-10,14),x,252+random.randint(-8,12),k%3==1,.72,.22)
def smoke(c,spots,seed=2):
    random.seed(seed); sm=Image.open("smoke.jpg").convert("L"); k=sm.width/500; sm=sm.crop((int(60*k),int(110*k),int(425*k),int(455*k))); sm=ImageEnhance.Contrast(sm.filter(ImageFilter.MedianFilter(3))).enhance(1.75)
    for x,y,sz,al in spots:
        t=sm.transpose(Image.FLIP_LEFT_RIGHT) if random.random()<.5 else sm; t=t.rotate(random.choice((-18,-8,0,9,20)),Image.BICUBIC,fillcolor=128).resize((sz,int(sz*.82)),Image.LANCZOS); g=np.asarray(t).astype(float)/255
        g=np.clip((g-.25)/.6,0,1); h_,w_=g.shape; yy,xx=np.mgrid[0:h_,0:w_]; lit=np.clip(1.15-yy/h_*.9,.25,1.1)
        col=np.stack([26+185*g*lit,22+128*g*lit,24+104*g*lit],2); r=np.sqrt(((xx-w_/2)/(w_*.5))**2+((yy-h_/2)/(h_*.5))**2); m=np.clip((1.0-r-.22*(1-g))/.22,0,1)
        im=Image.fromarray(np.clip(col,0,255).astype(np.uint8)); im.putalpha(Image.fromarray((m*255*al).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))); L=Image.new("RGBA",(W,H),(0,0,0,0)); L.paste(im,(int(x-w_/2),int(y-h_/2))); c.alpha_composite(L)
def balloons(c,x0,x1,ytop,seed,n=90,rmin=24,rmax=58,depth=85):
    rng=np.random.default_rng(seed); S=2; acc=Image.new("RGBA",(W*S,H*S),(0,0,0,0)); noise=Image.fromarray((rng.random((60,60))*255).astype(np.uint8)).resize((W*S,H*S),Image.BICUBIC); nz=np.asarray(noise).astype(float)/255
    P=[]
    for k in range(n):
        x=rng.uniform(x0,x1); v=rng.random(); r=rng.uniform(rmin,rmax)*(1.05-.3*v); y=ytop+v*depth+14*math.sin(x/55.)+8*math.sin(x/21.); P.append((y,x,r))
    for y,x,r in sorted(P):
        R=int(r*S); gy,gx=np.mgrid[-R:R+1,-R:R+1]/float(R); d2=gx*gx+gy*gy; z=np.sqrt(np.clip(1-d2,0,1)); l=np.clip(.55*z-.62*gy-.25*gx,0,1.2); X,Y=int(x*S),int(y*S)
        yy=np.clip(np.arange(Y-R,Y+R+1),0,H*S-1); xx=np.clip(np.arange(X-R,X+R+1),0,W*S-1); n_=nz[np.ix_(yy,xx)]; l=l*(.8+.4*n_); red=np.clip(gy*.9-.1,0,1)*z
        col=np.stack([34+170*l+120*red,26+112*l+8*red,28+88*l+8*red],2); m=np.clip((1-np.sqrt(d2)-.10*(n_-.5))*R/7,0,1)
        im=Image.fromarray(np.clip(col,0,255).astype(np.uint8)); im.putalpha(Image.fromarray((m*255).astype(np.uint8))); acc.paste(im,(X-R,Y-R),im)
    c.alpha_composite(acc.resize((W,H),Image.LANCZOS))
def billow(c,spots,seed=3):
    random.seed(seed); ph=Image.open("expl.jpg"); ph=ph.crop((0,160,1010,890)); L=ph.convert("L"); mk=L.filter(ImageFilter.GaussianBlur(9)).point(lambda v:max(0,min(255,(v-34)*6))); bl=Image.new("L",ph.size,0); ImageDraw.Draw(bl).rectangle((14,10,ph.width-10,ph.height-70),fill=255); mk=ImageChops.multiply(mk,bl.filter(ImageFilter.GaussianBlur(26)))
    g=np.asarray(ImageEnhance.Contrast(L).enhance(.95)).astype(float)/255; col=np.stack([44+172*g**1.15,34+92*g**1.5,34+52*g**1.9],2); fire=np.asarray(ph).astype(float); col=.42*col+.72*fire+np.array([16,14,16]); tex=Image.fromarray(np.clip(col,0,255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(3,90,2)); tex.putalpha(mk)
    for x,y,w,al,br in spots:
        t=tex.transpose(Image.FLIP_LEFT_RIGHT) if random.random()<.5 else tex; t=t.rotate(random.choice((-12,0,10)),Image.BICUBIC,expand=True).resize((w,int(w*.74)),Image.LANCZOS); a=t.split()[3].point(lambda v:int(v*al)); t=ImageEnhance.Brightness(t.convert("RGB")).enhance(br); t.putalpha(a); LL=Image.new("RGBA",(W,H),(0,0,0,0)); LL.paste(t,(int(x-w/2),int(y-w*.37))); c.alpha_composite(LL)
def badge(c,x,y):
    f1=ImageFont.truetype(LG,88); f2=ImageFont.truetype("F:/thumbkit/fonts/Montserrat-Black.ttf",36); im=Image.new("RGBA",(470,190),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((235,62),"MILLIONS",font=f1,fill=(255,255,255),anchor="mm",stroke_width=11,stroke_fill=(120,0,6)); d.rounded_rectangle((135,112,335,158),12,fill=(200,10,18)); d.text((235,135),"KILLED",font=f2,fill="white",anchor="mm")
    c.alpha_composite(im.rotate(4,Image.BICUBIC,expand=True),(x,y))
def bigwords(c,a,b):
    lay=Image.new("RGBA",(W,H),(0,0,0,0)); g=ImageDraw.Draw(lay)
    for yy in range(560,H): g.line((0,yy,W,yy),fill=(20,0,2,int(60*min(1,(yy-560)/100))))
    c.alpha_composite(lay); d=ImageDraw.Draw(c); sz=150
    while True:
        f=ImageFont.truetype(LG,sz); w=f.getlength(a+" ")+f.getlength(b)
        if w<1150: break
        sz-=3
    x=(W-w)/2
    for t,col in ((a+" ",(255,255,255)),(b,(255,40,40))): d.text((x,655),t,font=f,fill=col,anchor="lm",stroke_width=13,stroke_fill=(10,2,4)); x+=f.getlength(t)
c=O3.city_sky(R+"media/G5.jpg",(40,5,10),(240,110,30),horizon=.62,fy=.75,stars=False,seed=93,bright=.6); O3.explosion(c,93,big=600); skyline(c,3)
river(c,5); army(c)
put(c,"riders_fade2",500,1052,172,sat=1.1,con=1.15,lo=8); put(c,"khan3",640,196,96,sat=1.0,con=1.05,bri=1.0,lo=20)
river(c,5,596); billow(c,[(x,y,w,.98,b*1.12) for x,y,w,b in ((20,585,260,.6),(330,588,270,.6),(175,575,280,.7),(820,582,250,.6),(1240,580,270,.62),(935,596,260,.68),(1130,594,270,.66),(1030,580,250,.75),(90,612,230,.85),(270,616,230,.85),(395,612,190,.75),(870,620,210,.85),(1070,622,220,.88),(1215,618,220,.85))])
river(c,5,640); O.noah(c,"scared_full",575); badge(c,812,-12); bigwords(c,"RIVER OF","BLOOD"); p=OUT+"GK14_RIVER.jpg"; O.save(c,p); print(p)
