import os,glob,re,difflib,shutil,soundfile as sf,numpy as np
from faster_whisper import WhisperModel
O="F:/LastHours_exports/_gk33_vo/"; T=[l.strip() for l in open("../vo_lines.txt",encoding="utf-8") if l.strip() and l.strip()!="##"]; W=WhisperModel("medium.en",device="cpu",compute_type="int8",cpu_threads=8); n=lambda s:re.sub(r"[^a-z0-9' ]"," ",s.lower()).split()
ids=sorted({int(os.path.basename(f).split("_")[0]) for f in glob.glob(O+"fx/*.wav")})
for i in ids:
    best=None
    for f in [O+f"l{i:04d}.wav"]+sorted(glob.glob(O+f"fx/{i}_*.wav")):
        a,sr=sf.read(f,dtype="float32"); b=np.interp(np.arange(int(len(a)*16000/sr))/16000,np.arange(len(a))/sr,a).astype(np.float32); h=" ".join(s.text for s in W.transcribe(b,beam_size=5,condition_on_previous_text=False,initial_prompt="Temujin, Jamukha, Toghrul, Jebe, Subutai, Bukhara, Ain Jalut, Mamluks, caliph, Yassa.")[0]); r=difflib.SequenceMatcher(None,n(T[i]),n(h)).ratio()
        if best is None or r>best[0]+.004: best=(r,f,h)
    print(i,round(best[0],3),os.path.basename(best[1]),best[2][:170],flush=True)
    if "fx/" in best[1].replace(chr(92),"/"): shutil.copy(O+f"l{i:04d}.wav",O+f"fx/orig_{i}.bak"); shutil.copy(best[1],O+f"l{i:04d}.wav")
