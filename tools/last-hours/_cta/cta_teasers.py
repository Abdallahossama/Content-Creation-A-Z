"""The spoken end line for teaser Shorts that names the long video (owner, 26 Oct: Short -> long CTA must say which video):
Chatterbox, the creator's cloned voice (same reference clip as every file), 4 takes per line -> takes/t_<key>_<k>.wav.
Pick with pick_teasers.py (whisper) -> cta_t_<key>.wav. Pass keys to voice only those.
  E:/AskHabibiAI/venv-chatterbox/Scripts/python.exe cta_teasers.py"""
import os
os.environ.setdefault("HF_HOME", "E:/AskHabibiAI/hf"); os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
import numpy as np, soundfile as sf, torch
torch.set_num_threads(max(1, os.cpu_count() - 2))
from chatterbox.tts_turbo import ChatterboxTurboTTS
D = "D:/why habibi/_newchannel/_cta/"; os.makedirs(D + "takes", exist_ok=True)
LINES = {"khuld": "The full file: Saddam Hussein called a meeting. Sixty-six names were read out. Link below.",
         "gaddafi": "The full file: Gaddafi's basketball court gallows. Link below.",
         "franklin": "The full file: one hundred and twenty-nine men vanished in the Arctic. This is their last note. Link below.",
         "goering": "The full file: Hermann Goering was watched twenty-four seven. So how did he get cyanide? Link below.",
         "alcatraz46": "The full file: Alcatraz, nineteen forty-six. Marines dropped grenades through the roof. Link below.",
         "egyptair": "The full file: he left the cockpit for a hundred and seven seconds. Then the dive began. Link below.",
         "cyclops": "The full file: three hundred and six men vanished at sea. Their last message was about coal. Link below.",
         "indy": "The full file: nobody reported the USS Indianapolis missing for four days. Link below.",
         "coleroe": "The full file: counted at one o'clock. Gone from Alcatraz at one-thirty. Never found. Link below.",
         "gaddafi17": "The full file: Gaddafi's last convoy left at eight a.m. By eleven he was captured. Link below.",
         "vice28": "The full file: six hundred twenty-one murders. Five billion dollars in cash. Miami was the real Vice City. Link below."}
import sys
if len(sys.argv) > 1: LINES = {k: v for k, v in LINES.items() if k in sys.argv[1:]}     # only the keys named: cta_teasers.py goering
m = ChatterboxTurboTTS.from_pretrained(device="cpu"); m.prepare_conditionals("E:/AskHabibiAI/voice/ref_s01_12s.wav"); sr = m.sr
for key, text in LINES.items():
    for k in range(4):
        w = m.generate(text).squeeze(0).numpy().astype(np.float32); nz = np.where(np.abs(w) > 0.01)[0]
        if len(nz): w = w[max(0, nz[0] - int(0.03 * sr)): nz[-1] + int(0.08 * sr)]
        sf.write(D + f"takes/t_{key}_{k}.wav", w, sr, subtype="FLOAT"); print("take", key, k, round(len(w) / sr, 2), flush=True)
