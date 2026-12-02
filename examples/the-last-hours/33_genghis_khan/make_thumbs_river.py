import sys,math,random
src=open("make_thumbs_gk.py",encoding="utf-8").read().split("res=[]")[0]; exec(src)
import numpy as np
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
def river(c,seed):
    w=ImageEnhance.Contrast(Image.open("w16b.png").convert("L")).enhance(1.5); a=np.asarray(w).astype(float); lo,hi=np.percentile(a,4),np.percentile(a,98); a=np.clip((a-lo)/(hi-lo),0,1); hh,ww=a.shape
    top=285; yy,xx=np.mgrid[0:H,0:W].astype(float); d=np.clip((yy-top)/(H-top),.004,1); z=.30/(d+.12)
    u=((xx-640)*z*1.35+ww/2+60*np.sin(z*3))%(2*ww); u=np.where(u>=ww,2*ww-1-u,u); v=(z*620)%(2*hh); v=np.where(v>=hh,2*hh-1-v,v)
    t=a[np.clip(v,0,hh-1).astype(int),np.clip(u,0,ww-1).astype(int)]; t=np.asarray(Image.fromarray((t*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.1))).astype(float)/255
    t3=t[...,None]; dark=np.array([48,0,4.]); mid=np.array([168,3,12.]); brt=np.array([245,55,48.]); col=np.where(t3<.5,dark+(mid-dark)*t3*2,mid+(brt-mid)*(t3-.5)*2*.8)
    g=np.exp(-((xx-640)/(260+380*d))**2)*(1-d)**1.4; col=col+np.array([255,130,40])*(g*(.35+.5*t))[...,None]*.7; col*=(1.05-.25*d)[...,None]
    edge=top+7*np.sin(xx/64)+4*np.sin(xx/19); m=np.clip((yy-edge)/12,0,1); im=Image.fromarray(np.clip(col,0,255).astype(np.uint8)); im.putalpha(Image.fromarray((m*255).astype(np.uint8))); c.alpha_composite(im)
def skyline(c,seed):
    S=2; L=Image.new("RGBA",(W*S,H*S),(0,0,0,0)); d=ImageDraw.Draw(L); random.seed(seed); col=(28,8,8,255); y0=310
    for x,w,h in [(i,random.randint(34,80),random.randint(40,95)) for i in range(370,1280,44)]:
        d.rectangle([x*S,(y0-h)*S,(x+w)*S,y0*S],fill=col)
        if random.random()<.4: d.pieslice([x*S,(y0-h-w*.55)*S,(x+w)*S,(y0-h+w*.55)*S],180,360,fill=col)
    for x,h in ((430,190),(800,215),(1235,175)):
        d.rectangle([(x-8)*S,(y0-h)*S,(x+8)*S,y0*S],fill=col); d.rectangle([(x-13)*S,(y0-h*.8)*S,(x+13)*S,(y0-h*.76)*S],fill=col); d.polygon([((x-9)*S,(y0-h)*S),((x+9)*S,(y0-h)*S),(x*S,(y0-h-34)*S)],fill=col)
    c.alpha_composite(L.resize((W,H),Image.LANCZOS))
def badge(c,x,y):
    f1=ImageFont.truetype(LG,88); f2=ImageFont.truetype("F:/thumbkit/fonts/Montserrat-Black.ttf",36); im=Image.new("RGBA",(470,190),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((235,62),"200,000",font=f1,fill=(255,255,255),anchor="mm",stroke_width=11,stroke_fill=(120,0,6)); d.rounded_rectangle((135,112,335,158),12,fill=(200,10,18)); d.text((235,135),"KILLED",font=f2,fill="white",anchor="mm")
    c.alpha_composite(im.rotate(4,Image.BICUBIC,expand=True),(x,y))
def bigwords(c,a,b):
    lay=Image.new("RGBA",(W,H),(0,0,0,0)); g=ImageDraw.Draw(lay)
    for yy in range(560,H): g.line((0,yy,W,yy),fill=(20,0,2,int(120*min(1,(yy-560)/100))))
    c.alpha_composite(lay); d=ImageDraw.Draw(c); sz=150
    while True:
        f=ImageFont.truetype(LG,sz); w=f.getlength(a+" ")+f.getlength(b)
        if w<1150: break
        sz-=3
    x=(W-w)/2
    for t,col in ((a+" ",(255,255,255)),(b,(255,40,40))): d.text((x,655),t,font=f,fill=col,anchor="lm",stroke_width=13,stroke_fill=(10,2,4)); x+=f.getlength(t)
c=O3.city_sky(R+"media/G5.jpg",(40,5,10),(240,110,30),horizon=.62,fy=.75,stars=False,seed=93,bright=.6); O3.explosion(c,93,big=600); skyline(c,3)
river(c,5); put(c,"khan3",640,196,96,sat=1.0,con=1.05,bri=1.0,lo=20); put(c,"riders_fade2",372,1078,186,sat=1.1,con=1.15,lo=8); O.noah(c,"scared_full",575); badge(c,812,-12); bigwords(c,"RIVER OF","BLOOD"); p=OUT+"GK9_RIVER.jpg"; O.save(c,p); print(p)
