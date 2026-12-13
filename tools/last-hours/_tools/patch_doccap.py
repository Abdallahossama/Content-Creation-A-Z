# patch_doccap.py <render.py>: document pages go dark behind the captions and the source label (no text over text),
# and the red underline sits in the gap above the next line (on tight typed pages it used to strike that line through)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "DOCBAND" in s: print("doccap already"); sys.exit()
a = '''        uu = ease((t - tm - 0.1) / 0.3); ImageDraw.Draw(c).rectangle((sx0 + 10, sy1 + 4, sx0 + 10 + (sx1 - sx0 - 20) * uu, sy1 + 11), fill=RED)
'''
assert s.count(a) == 1
s = s.replace(a, '''        uu = ease((t - tm - 0.1) / 0.3); ImageDraw.Draw(c).rectangle((sx0 + 10, uy, sx0 + 10 + (sx1 - sx0 - 20) * uu, uy + 6), fill=RED)
''')
a = "        spotlight(c, (sx0, sy0, sx1, sy1), ease((t - tm) / 0.35))\n"; assert s.count(a) == 1
s = s.replace(a, '''        low = [r["box"] for r in rows if abs(r["box"][3] * k - b[3]) < 3] or [(0, b[1] / k, 0, b[3] / k)]; mid = (low[0][1] + low[0][3]) / 2 * k; lh = (low[0][3] - low[0][1]) * k
        nx = [r["box"][1] * k for r in rows if r["box"][1] * k > mid + lh * 0.25]; uy = sy1 + 4
        if nx: g0, g1 = (b[3] - cy) * s + H / 2, (min(nx) - cy) * s + H / 2; uy = min(uy, (g0 + g1) / 2 - 3 if g1 - g0 < 24 else g0 + 8)
        sy1 = min(sy1, uy + 8)
''' + a)
a = "    c = L.vignette(c, 0.45); tag(c, a.get(\"tag\") or DT.get(rid)); return c\n"
i = s.index("def doc_frame"); j = s.index(a, i)
s = s[:j] + '''    yy = np.arange(H); g = np.maximum(np.clip((yy - 860) / 60, 0, 1), np.clip((112 - yy) / 34, 0, 1))[:, None] * 246       # DOCBAND
    lay = Image.new("RGBA", (W, H), (14, 14, 16, 0)); lay.putalpha(Image.fromarray(np.repeat(g, W, 1).astype(np.uint8))); c = c.convert("RGBA"); c.alpha_composite(lay)
''' + s[j:]
open(p, "w", encoding="utf-8").write(s); print("doccap patched")
