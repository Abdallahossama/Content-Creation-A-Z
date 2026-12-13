"""Serious-doc patch for files 34+ (after build_render_saddam.py <key>): Noah end screen + sparing host cutaways, file label,
Luckiest Guy numbers, master to F:, any-length VO gaps, absolute music levels.   python patch_doc.py <render> <key> "<FILE label>" """
import sys
P, KEY, LABEL = sys.argv[1:4]; s = open(P, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:70], s.count(a)); s = s.replace(a, b)
rep('import mshorts as MS ', 'sys.path.insert(0, "D:/why habibi/_newchannel/_tools/kit"); import K as _K; _K.fast()\n' 'sys.path.insert(0, "D:/why habibi/_newchannel/_tools"); import hostkit as HK      # Noah, the File Keeper\n'
    f'BP.LABEL["{KEY}"] = "{LABEL}"; BP.NEXT["{KEY}"] = "A NEW FILE EVERY WEEK"\nimport mshorts as MS ')
rep('def COUNTER(steps,', 'def HOST(expr, name=None): return ("host", dict(expr=expr, name=name))\ndef COUNTER(steps,')
rep('    elif kind == "midask":                                     # frozen-feel', '    elif kind == "host": c = HK.cutaway(t, t0, t1, a["expr"], name=a.get("name"))\n    elif kind == "midask":                                     # frozen-feel')
i = s.index('    elif kind == "end":                                        # the File Keeper end card'); j = s.index('    else:\n        c = Image.new("RGBA", (W, H), INK + (255,))', i)
s = s[:i] + ('    elif kind == "end":                                        # Noah end screen\n'
             '        wsb = next((x for x in (wt(l, "subscrib") for l in range(ENDL, len(LINES))) if x), None); c = HK.end_screen(t - t0, sub_at=(wsb - t0) if wsb else None)\n') + s[j:]
rep('if kind not in ("tcard", "end"): draw_badge(c, t)', 'if kind not in ("tcard", "end", "host"): draw_badge(c, t)')
import re
s, n = re.subn(r"b - a >= int\(0?\.3 \* VSR\)", "b - a >= int(0.1 * VSR)", s); assert n == 1, n
LG, MX = '"F:/thumbkit/fonts/LuckiestGuy-Regular.ttf"', '"F:/thumbkit/fonts/Montserrat-ExtraBold.ttf"'
rep('f = L.font(COND, int(a.get("size", 420) * (1.15 - 0.15 * u)))\n        ImageDraw.Draw(c).text((W / 2, H / 2 - 60), s, font=f, fill=(RED if a["red"] else BONE), anchor="mm")',
    f'f = L.font({LG}, int(a.get("size", 420) * 0.85 * (1.15 - 0.15 * u)))\n        while f.getlength(s) > W * 0.9 and f.size > 80: f = L.font({LG}, f.size - 10)\n'
    '        ImageDraw.Draw(c).text((W / 2, H / 2 - 60), s, font=f, fill=((235, 60, 50) if a["red"] else (255, 204, 0)), anchor="mm", stroke_width=10, stroke_fill=(0, 0, 0))')
rep('os.makedirs(ROOT + "export", exist_ok=True); out = ROOT + "export/" + name', 'os.makedirs("F:/LastHours_exports", exist_ok=True); out = "F:/LastHours_exports/" + name')
open(P, "w", encoding="utf-8").write(s); print("doc-patched", P)
