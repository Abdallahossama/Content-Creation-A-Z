"""sheets.py <key>   export/UPLOAD_COPY_PASTE.txt from upload.txt ({CH} = real chapter times) + captions_en.txt (Studio: without timing)"""
import sys, subprocess; from K import *
R = root(sys.argv[1]); ch = subprocess.run([sys.executable, R + f"render_{sys.argv[1]}.py", "chapters"], capture_output=True, text=True, encoding="utf-8").stdout
ch = "\n".join(l.strip() for l in ch.splitlines() if re.match(r"\s*\d+:\d\d ", l)); t = open(R + "upload.txt", encoding="utf-8").read(); assert "{CH}" in t and ch, ch
open(R + "export/UPLOAD_COPY_PASTE.txt", "w", encoding="utf-8").write(t.replace("{CH}", ch))
open(R + "export/captions_en.txt", "w", encoding="utf-8").write("\n\n".join(x for x, _ in lines(R + "vo_lines.txt"))); print(ch)
