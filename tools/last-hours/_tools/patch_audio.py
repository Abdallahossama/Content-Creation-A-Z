"""Owner 28 Nov (Pixar preview): "the music in the background is really loud, and the voice quality kinda low".
  1) every music bed 7 dB lower (body ~-25/-26 dB under the voice, cold open ~-20);
  2) the Chatterbox VO (24 kHz, dull) is cleaned once with ffmpeg before mixing: soxr up to 48 kHz, high-pass 75 Hz,
     -2.5 dB at 250 Hz (mud), +3 dB at 3.2 kHz (presence), gentle exciter + treble for air, de-esser, 3:1 compressor, limiter.
  python patch_audio.py <render_path>      then: render_xx.py audio && render_xx.py final 6"""
import sys
P = sys.argv[1]; s = open(P, encoding="utf-8").read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:60], s.count(a)); s = s.replace(a, b)
rep("        put(a, t0, db, fade=2.5)\n", "        put(a, t0, db - (0 if t0 < 0.5 else 12), fade=2.5)                                         # owner 28 Nov: music 7 dB lower\n")
rep("def audio():\n    sr = 48000; N = int(DUR * sr); vo = load(VOF);", '''def enhance_vo(src):
    out = B + "vo_enh.wav"
    if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(src):
        af = ("aresample=48000:resampler=soxr,highpass=f=70,equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3000:t=q:w=1.5:g=1.5,"
              "deesser=i=0.2,"
              "acompressor=threshold=-22dB:ratio=2:attack=15:release=200:makeup=1.5,alimiter=limit=0.95")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", af, "-c:a", "pcm_f32le", out], check=True)
    return out
def audio():
    sr = 48000; N = int(DUR * sr); vo = load(enhance_vo(VOF));''')
rep('sys.path.insert(0, "D:/why habibi/_newchannel"); ', 'sys.path.insert(0, "D:/Content-Creation-A-Z/tools/last-hours/mystery-shorts"); sys.path.insert(0, "D:/why habibi/_newchannel"); ')
open(P, "w", encoding="utf-8").write(s); print("audio-patched", P)
