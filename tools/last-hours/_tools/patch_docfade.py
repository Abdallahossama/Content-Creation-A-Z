# patch_docfade.py <render.py>: DOCFADE = {page: source y (0-1)}; below that line the page fades into shadow (no injury text on screen)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "DOCFADE =" not in s: print("no DOCFADE"); sys.exit()
a = "    c = L.vignette(c, 0.45); tag(c, a.get(\"tag\") or DT.get(rid)); return c\n"; assert s.count(a) >= 1
s = s.replace(a, '''    if rid in DOCFADE:
        yy = (DOCFADE[rid] * src.height - cy) * s + H / 2; g = np.clip((np.arange(H) - yy + 30) / 40, 0, 1)[:, None] * 250
        lay = Image.new("RGBA", (W, H), (14, 14, 16, 0)); lay.putalpha(Image.fromarray(np.repeat(g, W, 1).astype(np.uint8))); c = c.convert("RGBA"); c.alpha_composite(lay)
''' + a, 1); open(p, "w", encoding="utf-8").write(s); print("docfade patched")
