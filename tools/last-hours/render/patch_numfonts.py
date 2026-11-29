"""Owner 29 Nov: big numbers on TOON/COUNTER cards in Luckiest Guy (thumbnail font) with outline, small lines + host captions in
Montserrat ExtraBold; master goes to F:/LastHours_exports.   python patch_numfonts.py <render_path>"""
import sys
P = sys.argv[1]; s = open(P, encoding="utf-8").read()
LG, MX = '"F:/thumbkit/fonts/LuckiestGuy-Regular.ttf"', '"F:/thumbkit/fonts/Montserrat-ExtraBold.ttf"'
for a, b in [('f = L.font(COND, 190); fs = L.font(COND, 54)', f'f = L.font({LG}, 170); fs = L.font({MX}, 44)'),
             ('while f.getlength(a["num"]) > W * 0.42 and f.size > 90: f = L.font(COND, f.size - 10)', f'while f.getlength(a["num"]) > W * 0.42 and f.size > 90: f = L.font({LG}, f.size - 10)'),
             ('f = L.font(COND, int(a.get("size", 420) * (1.15 - 0.15 * u)))\n        ImageDraw.Draw(c).text((W / 2, H / 2 - 60), s, font=f, fill=(RED if a["red"] else BONE), anchor="mm")',
              f'f = L.font({LG}, int(a.get("size", 420) * 0.85 * (1.15 - 0.15 * u)))\n        while f.getlength(s) > W * 0.9 and f.size > 80: f = L.font({LG}, f.size - 10)\n        ImageDraw.Draw(c).text((W / 2, H / 2 - 60), s, font=f, fill=(RED if a["red"] else BONE), anchor="mm", stroke_width=10, stroke_fill=(0, 0, 0))'),
             ('if CAP_SF is None: CAP_SF = L.font(COND, 84)', f'if CAP_SF is None: CAP_SF = L.font({MX}, 70)')]:
    assert s.count(a) == 1, a[:50]; s = s.replace(a, b)
s = s.replace('os.makedirs(ROOT + "export", exist_ok=True); out = ROOT + "export/" + name', 'os.makedirs("F:/LastHours_exports", exist_ok=True); out = "F:/LastHours_exports/" + name')
open(P, "w", encoding="utf-8").write(s); print("numfonts-patched", P)
