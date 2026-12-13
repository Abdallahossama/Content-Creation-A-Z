"""pages.py <key> <rid> <page,page,...>   text PDF -> media/<rid>p<n>_page.png + build/ocr/<rid>p<n>.json (line boxes)"""
import sys, os, json, glob, pymupdf as fitz; from K import *
R = root(sys.argv[1]); rid = sys.argv[2]; z = 2.4; os.makedirs(R + "build/ocr", exist_ok=True); doc = fitz.open(glob.glob(R + f"media/{rid}_*.pdf")[0])
for n in map(int, sys.argv[3].split(",")):
    page = doc[n - 1]; page.get_pixmap(matrix=fitz.Matrix(z, z), alpha=False).save(f"{R}media/{rid}p{n}_page.png"); rows = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            t = "".join(s["text"] for s in l["spans"]).strip()
            if t: rows.append({"text": t, "box": [v * z for v in l["bbox"]]})
    rows.sort(key=lambda r: (round(r["box"][1] / 6), r["box"][0])); json.dump(rows, open(f"{R}build/ocr/{rid}p{n}.json", "w", encoding="utf-8"), ensure_ascii=False)
    print(f"== p{n}"); [print(i, r["text"][:140]) for i, r in enumerate(rows)]
