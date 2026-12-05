"""4 Dec owner: 'a lot of silence moments' after jokes -> tighten. Line gap 0.12 s (section 0.30), inner pauses capped 0.14 s, line 7 (one-star review) cut to a stub."""
import json, numpy as np, soundfile as sf
O="F:/LastHours_exports/_pr32_vo2/"; V="D:/why habibi/_newchannel/32_prohibition/vo/"
L=[]
for l in open(V+"vo_tts.txt",encoding="utf-8"):
    l=l.strip()
    if not l: continue
    if l=="##": L[-1]=(L[-1][0],.9)
    else: L.append((l,.38))
CUT=set(); GAP,SEC,CAP,TH=0.12,0.30,0.14,0.006
W={d["line"]:d for d in json.load(open(V+"vo_words_v1_loose.json",encoding="utf-8"))}
P=[];new=[];old_t=0.0;new_t=0.0;sr=None
for i,(t,p) in enumerate(L):
    y,sr=sf.read(O+f"l{i:04d}.wav",dtype="float32"); n=len(y)
    if i in CUT:
        seg=np.full(int(.02*sr),1e-6,np.float32); keep=[]
    else:
        q=np.abs(y)>TH; idx=np.where(q)[0]; a=max(0,idx[0]-int(.02*sr)); b=min(n,idx[-1]+int(.06*sr))
        # silent runs inside [a,b) longer than CAP -> shorten to CAP
        keep=[]; s=a; j=a; parts=[]
        qq=q[a:b]; d=np.diff(np.concatenate([[1],qq.astype(np.int8),[1]])); st=np.where(d==-1)[0]; en=np.where(d==1)[0]
        cur=a
        for u,v in zip(st,en):
            if (v-u)>CAP*sr:
                cut0=a+u+int(CAP*sr/2); cut1=a+v-int(CAP*sr/2)
                parts.append((cur,cut0)); cur=cut1
        parts.append((cur,b)); keep=parts
        seg=np.concatenate([y[x0:x1] for x0,x1 in parts]); seg[seg==0]=1e-6
    # map old abs time -> new abs time for this line
    def m(tt,old_t=old_t,new_t=new_t,keep=keep):
        loc=(tt-old_t)*sr; acc=0
        for x0,x1 in keep:
            if loc<x0: return new_t+acc/sr
            if loc<=x1: return new_t+(acc+loc-x0)/sr
            acc+=x1-x0
        return new_t+acc/sr
    d=W.get(i)
    ws=[] if (i in CUT or d is None) else [dict(w,s=round(m(w["s"]),3),e=round(m(w["e"]),3)) for w in d["words"]]
    new.append({"line":i,"start":round(new_t,4),"words":ws})
    P.append(seg); new_t+=len(seg)/sr
    g=SEC if p>.5 else GAP; P.append(np.zeros(int(g*sr),np.float32)); new_t+=int(g*sr)/sr
    old_t+=(n+int(p*sr))/sr
print("old total %.1f"%old_t)
v=np.concatenate(P); sf.write(V+"pr_vo_v2.wav",v,sr,subtype="FLOAT")
json.dump(new,open(V+"vo_words.json","w",encoding="utf-8"))
print("new total %.1f lines %d"%(len(v)/sr,len(L)))
