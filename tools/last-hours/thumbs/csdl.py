import json, sys, time, urllib.request, urllib.parse, urllib.error
UA = {"User-Agent": "TheLastHoursResearch/1.0 python-urllib"}
def get(u, tries=4):
    for k in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(60)
for line in sys.stdin.read().strip().splitlines():
    name, f = line.split("\t")
    try:
        q = json.loads(get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(action="query", prop="imageinfo", iiprop="url", iiurlwidth=1400, titles=f, format="json"))))
        info = list(q["query"]["pages"].values())[0]["imageinfo"][0]; u = info.get("thumburl") or info["url"]
        ext = u.split("?")[0].rsplit(".", 1)[-1].lower(); open(f"{name}.{ext}", "wb").write(get(u)); print(name, "ok", ext)
    except Exception as e: print(name, "ERR", repr(e)[:90])
    sys.stdout.flush(); time.sleep(4)
