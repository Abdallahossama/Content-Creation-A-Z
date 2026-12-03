"""v2 voice (owner 2 Dec: 'really much better'): 1-2 sentence chunks, best of 2-4 takes by pitch movement + pace. Resumable per line."""
import os,re,sys; os.environ["HF_HOME"]="E:/AskHabibiAI/hf"; os.environ["HF_HUB_DISABLE_XET"]="1"
import numpy as np, soundfile as sf, torch, librosa; torch.set_num_threads(6)
from chatterbox.tts_turbo import ChatterboxTurboTTS
O="F:/LastHours_exports/_pr32_vo2/"; V="D:/why habibi/_newchannel/32_prohibition/vo/"
m=ChatterboxTurboTTS.from_pretrained(device="cpu"); m.prepare_conditionals("E:/AskHabibiAI/voice/ref_s01_12s.wav"); sr=m.sr
L=[]
for l in open(V+"vo_tts.txt",encoding="utf-8"):
    l=l.strip()
    if not l: continue
    if l=="##": L[-1]=(L[-1][0],.9)
    else: L.append((l,.38))
for i,(t,_) in enumerate(L):
    fp=O+f"l{i:04d}.wav"
    if os.path.exists(fp): continue
    g=[]
    for x in re.split(r"(?<=[.?!])\s+",t):
        if g and len(g[-1])<55: g[-1]+=" "+x
        else: g.append(x)
    if len(g)>1 and len(g[-1])<18: g[-2:]=[g[-2]+" "+g[-1]]
    out=[]
    for j,x in enumerate(g):
        best=None
        for k in range(4):
            torch.manual_seed(1000*i+10*j+k); w=m.generate(x,temperature=.9 if k%2 else .75).squeeze(0).numpy().astype(np.float32); nz=np.where(np.abs(w)>.01)[0]
            if not len(nz): continue
            w=w[max(0,nz[0]-600):nz[-1]+1900]; f0=librosa.yin(w,fmin=65,fmax=300,sr=sr); r=librosa.feature.rms(y=w)[0]; n=min(len(f0),len(r)); v=f0[:n][r[:n]>.03]
            live=float(np.std(12*np.log2(v/np.median(v)))) if len(v)>5 else 0; cps=len(x)/(len(w)/sr); sc=min(live,7)-abs(cps-16)*.35
            if best is None or sc>best[0]: best=(sc,w)
            if k>=1 and best[0]>4.0: break
        out.append(best[1]); out.append(np.full(int(sr*.2),1e-6,np.float32)) if j<len(g)-1 else None
    y=np.concatenate(out); y[y==0]=1e-6; sf.write(fp+".part.wav",y,sr,subtype="FLOAT"); os.replace(fp+".part.wav",fp); print(i,len(L),flush=True)
P=[]
for i,(t,p) in enumerate(L): P+=[sf.read(O+f"l{i:04d}.wav",dtype="float32")[0],np.zeros(int(p*sr),np.float32)]
sf.write(V+"pr_vo_v2.wav",np.concatenate(P),sr,subtype="FLOAT"); print("WROTE",len(np.concatenate(P))/sr,flush=True)
