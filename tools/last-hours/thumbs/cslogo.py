import json, sys, time, urllib.request, urllib.parse, urllib.error
UA = {"User-Agent": "TheLastHoursResearch/1.0 python-urllib"}
def api(**p):
    p["format"] = "json"
    for k in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p), headers=UA), timeout=30))
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(60)
for line in sys.stdin.read().strip().splitlines():
    name, q = line.split("\t")
    r = api(action="query", list="search", srnamespace=6, srsearch=q, srlimit=6)["query"]["search"]
    print(name, "|", " || ".join(x["title"] for x in r)); sys.stdout.flush(); time.sleep(3)
