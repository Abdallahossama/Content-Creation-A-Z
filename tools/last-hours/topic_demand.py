"""Measure YouTube demand for topics (public listings only, no login).
  uv run --no-project python topic_demand.py "noriega vatican embassy" "whitey bulger death"
Prints, for videos of 7+ min: all-time count over 500K, this-year count over 100K, then this year's top hits with the channel's subs.
"""
import json, subprocess, sys, urllib.parse
def yt(*a): return subprocess.run(["uvx", "yt-dlp", *a], capture_output=True, text=True, encoding="utf-8").stdout
def search(q, sp):
    u = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(q) + "&sp=" + sp
    try: return [e for e in json.loads(yt("--flat-playlist", "-J", "--playlist-end", "20", u))["entries"] if (e.get("duration") or 0) >= 420]
    except Exception: return []
for q in sys.argv[1:]:
    allt, yr = search(q, "CAMSAhAB"), search(q, "EgQIBRAB"); v = lambda e: e.get("view_count") or 0
    if yr and not any(map(v, yr)): print("!! view counts missing, run again:", q); continue
    print(f"\n## {q}: all-time 500K+ = {sum(v(e) >= 5e5 for e in allt)}, this year 100K+ = {sum(v(e) >= 1e5 for e in yr)} of {len(yr)}")
    for e in sorted(yr, key=v, reverse=True)[:6]:
        s = yt("--skip-download", "--print", "%(channel_follower_count)s subs, %(upload_date)s", "https://youtu.be/" + e["id"]).strip() if v(e) >= 1e5 else ""
        print(f"  {v(e)/1e3:.0f}K | {e.get('channel')} ({s}) | {e['title'][:90]} | {e['id']}")
