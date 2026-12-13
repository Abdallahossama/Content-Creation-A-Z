"""Owner 29 Nov: captions "look like the CapCut default". New bottom captions: heavy rounded sans (research: Montserrat is the
most used caption face, ExtraBold/Black), white with a thick black outline + soft drop shadow, no grey box, the spoken word
highlighted. Style chosen with LH_CAPSTYLE (A Montserrat/yellow word, B Poppins/green pill, C Luckiest Guy/yellow pop).
  python patch_caps.py <render_path>"""
import sys
P = sys.argv[1]; s = open(P, encoding="utf-8").read()
a = s.index("    if CAP_F is None: CAP_F = L.font(COND, 62)"); b = s.index("    c.alpha_composite(lay)\n", a) + len("    c.alpha_composite(lay)\n")
s = s[:a] + '''    st = CAPSTYLE; fp, size, sw = {"A": ("F:/thumbkit/fonts/Montserrat-ExtraBold.ttf", 62, 7), "B": ("F:/thumbkit/fonts/Poppins-ExtraBold.ttf", 62, 6),
                                     "C": ("F:/thumbkit/fonts/LuckiestGuy-Regular.ttf", 66, 8)}[st]
    words = [w for _, w in cur]; f = L.font(fp, size)
    while True:
        sp = f.getlength(" ") + (30 if st == "B" else 0); ws = [f.getlength(w) for w in words]; gaps = [0 if w.endswith("-") else sp for w in words]; tw = sum(ws) + sum(gaps[:-1])
        if tw <= W * 0.84 or f.size <= 44: break
        f = L.font(fp, f.size - 4)
    x0 = W / 2 - tw / 2; y = CAP_Y - 8
    act = None
    for k, (tm, w) in enumerate(cur):
        nxt = cur[k + 1][0] if k + 1 < len(cur) else tm + 0.6
        if tm <= t < nxt: act = k
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); x = x0          # soft drop shadow under everything
    for k, w in enumerate(words): ds.text((x + 4, y + 6), w, font=f, fill=(0, 0, 0, 200), anchor="lm", stroke_width=sw, stroke_fill=(0, 0, 0, 200)); x += ws[k] + gaps[k]
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); x = x0
    for k, w in enumerate(words):
        on = k == act
        if st == "B" and on:
            bb = d.textbbox((x, y), w, font=f, anchor="lm"); d.rounded_rectangle((bb[0] - 22, bb[1] - 16, bb[2] + 22, bb[3] + 18), 18, fill=(60, 200, 95, 255), outline=(0, 0, 0, 255), width=5)
            d.text((x, y), w, font=f, fill=(255, 255, 255, 255), anchor="lm", stroke_width=sw, stroke_fill=(0, 0, 0, 255))
        elif st == "C" and on:
            g = L.font(fp, int(f.size * 1.12)); d.text((x + ws[k] / 2, y - 2), w, font=g, fill=(255, 214, 0, 255), anchor="mm", stroke_width=sw + 1, stroke_fill=(0, 0, 0, 255))
        else:
            d.text((x, y), w, font=f, fill=((255, 214, 0) if on else (255, 255, 255)) + (255,), anchor="lm", stroke_width=sw, stroke_fill=(0, 0, 0, 255))
        x += ws[k] + gaps[k]
    c.alpha_composite(lay)
''' + s[b:]
s = s.replace("CAP_Y, CAP_F = 996, None", 'CAP_Y, CAP_F = 996, None\nCAPSTYLE = os.environ.get("LH_CAPSTYLE", "A")          # owner 29 Nov: A chosen (Montserrat ExtraBold, yellow spoken word)', 1)
open(P, "w", encoding="utf-8").write(s); print("caps-patched", P)
