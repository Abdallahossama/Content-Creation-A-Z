import os,re,sys; os.environ["HF_HOME"]="E:/AskHabibiAI/hf"; os.environ["HF_HUB_DISABLE_XET"]="1"
import numpy as np, soundfile as sf, torch; torch.set_num_threads(6)
from chatterbox.tts_turbo import ChatterboxTurboTTS
O="F:/LastHours_exports/_pr32_vo2/"; os.makedirs(O+"fx",exist_ok=True); T=[l.strip() for l in open("vo_tts.txt",encoding="utf-8") if l.strip() and l.strip()!="##"]
m=ChatterboxTurboTTS.from_pretrained(device="cpu"); m.prepare_conditionals("E:/AskHabibiAI/voice/ref_s01_12s.wav"); sr=m.sr
for i in map(int,sys.argv[1:]):
    g=[]
    for x in re.split(r"(?<=[.?!])\s+",T[i]):
        if g and len(g[-1])<55: g[-1]+=" "+x
        else: g.append(x)
    if len(g)>1 and len(g[-1])<18: g[-2:]=[g[-2]+" "+g[-1]]
    for k in range(4):
        f=O+f"fx/{i}_{k}.wav"
        if os.path.exists(f): continue
        out=[]
        for j,x in enumerate(g):
            torch.manual_seed(7000+100*i+10*j+k); w=m.generate(x,temperature=(.7,.8,.85,.75)[k]).squeeze(0).numpy().astype(np.float32); nz=np.where(np.abs(w)>.01)[0]; w=w[max(0,nz[0]-600):nz[-1]+1900]; out+=[w]+([np.full(int(sr*.2),1e-6,np.float32)] if j<len(g)-1 else [])
        y=np.concatenate(out); y[y==0]=1e-6; sf.write(f,y,sr,subtype="FLOAT")
    print("line",i,flush=True)
print("FXDONE")
