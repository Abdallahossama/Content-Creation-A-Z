# patch_tcard.py <render.py>: title-card words never run over the picture card (13 Dec 2026)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = s.index('    big = a["big"]; size = 140 if len(big) < 11 else 104'); b = s.index("    return c\n", a)
new = '''    big = a["big"]; lim = int(W * 0.72 - card.width / 2) - 55 - 110; size = 140
    while size > 56 and L.font(L.TYPE, size).getlength(big) > lim: size -= 4
    L.typewriter(c, big, t, t0 + 0.05, 110, H / 2 - 60, size=size, cps=12, anchor="lm", cursor=False)
    parts = [a["sub"]]
    if L.font(SER, 50).getlength(a["sub"]) > lim: parts = [x.strip() for x in a["sub"].split("\\u00b7")]
    ss = 50
    while ss > 30 and max(L.font(SER, ss).getlength(x) for x in parts) > lim: ss -= 2
    for k, x in enumerate(parts): L.text(c, x, 115, H / 2 + 60 + k * 62, ss, BONE, SER, anchor="lm", alpha=ease((t - t0 - 0.9 - 0.15 * k) / 0.4))
    L.rule(c, 115, min(760, 110 + lim), H / 2 + 110 + 62 * (len(parts) - 1), t, t0 + 1.1)
'''
s = s[:a] + new + s[b:]; open(p, "w", encoding="utf-8").write(s); print("tcard patched")
