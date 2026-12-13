ROOT = "D:/why habibi/_newchannel/36_edmund_fitzgerald/"
VO = "fitz_vo.wav"
ENDL = 70
SHOTS = ROOT + "shots_fitz.py"
DOCS = tuple(f"R{n}" for n in (1, 2, 3, 4, 5, 6, 7, 8, 9, 14, 17)) + ("R22p1", "H8", "E1")
ENDBG = "A2"
NAME = "TheLastHours_36_Edmund_Fitzgerald.mp4"
DOC = '''"""The Last Hours #36: the Edmund Fitzgerald, 9-10 November 1975, told through the radio calls in the USCG and NTSB reports.
No remains, no SOS, no song lyrics, no voice presented as real audio. Facts: research/research.md.
  python render_fitz36.py times | qa [t..] | seg i n | audio | final n | chapters | prep"""
'''
TBLOCK = r'''CROP = {}
GT, USCG, CR, NTSB, ILL = "GARY TODD, CC0", "U.S. COAST GUARD", "COAST GUARD CASUALTY REPORT, 1977", "NTSB, 1978", "ILLUSTRATIVE  ·  PEXELS"
GM = "EDMUND FITZGERALD, 1971  ·  GREENMARS, CC BY-SA 3.0"
TB = {"A1": f"EDMUND FITZGERALD  ·  {USCG}", "A2": "EDMUND FITZGERALD  ·  U.S. ARMY CORPS OF ENGINEERS", "A3": "HER STERN, SOO LOCKS  ·  U.S. ARMY CORPS OF ENGINEERS", "A4": GM, "A5": GM, "A6": GM,
      "B1": f"THE ANDERSON, DULUTH, NOV 1975  ·  {GT}", "B2": f"THE ANDERSON, NOV 1975  ·  {GT}", "B3": f"THE ANDERSON, 1978  ·  {GT}", "B4": f"THE ANDERSON, DULUTH  ·  {GT}", "B5": f"THE ANDERSON  ·  {GT}", "B7": f"A SEARCHLIGHT ON THE LAKES, 2014  ·  {USCG}",
      "C4": f"TACONITE IN ANOTHER LAKER'S HOLD, 1978  ·  {GT}", "C1": "ORE DOCKS, SUPERIOR, WISCONSIN, 1973  ·  EPA / NARA", "C2": "SUPERIOR HARBOR, 1973  ·  EPA / NARA", "C5": f"HATCHES OF ANOTHER LAKER, 1978  ·  {GT}", "C6": f"THE DECK OF ANOTHER LAKER, 1978  ·  {GT}", "C7": "WHEELHOUSE OF A MUSEUM LAKER  ·  CHRIS LIGHT, CC BY-SA 4.0",
      "C8": "DECK VENT ON A MUSEUM LAKER  ·  CHRIS LIGHT, CC BY-SA 4.0", "C9": "ENGINE ROOM OF A MUSEUM LAKER", "C10": "TACONITE PELLETS  ·  JAMES ST. JOHN, CC BY 2.0", "D1": "LAKE SURVEY CHART No. 9, 1973  ·  NOAA", "D7": "LAKE SUPERIOR FROM SPACE  ·  NASA",
      "D9": "CARIBOU ISLAND, 2019  ·  DUCKMINSTER, CC BY-SA 4.0", "E1": "WEATHER MAP, 10 NOV 1975  ·  NOAA", "E4": "WAVES AT 7 PM, COMPUTER MODEL, 2006  ·  NOAA", "E5": "WIND AT 7 PM, COMPUTER MODEL, 2006  ·  NOAA",
      "F1": f"WHITEFISH POINT  ·  {USCG}", "F2": "WHITEFISH POINT TODAY  ·  TCP04, CC BY 4.0", "F3": "WHITEFISH POINT  ·  DEB NYSTROM, CC BY 2.0", "F4": "SPLIT ROCK LIGHTHOUSE, 10 NOV 2009  ·  ANITA RITENOUR, CC BY 2.0",
      "G1": "USCGC WOODRUSH  ·  EPA / MINNESOTA SEA GRANT", "G3": f"HH-52A RESCUE HELICOPTER, 1960s  ·  {USCG}", "G8": f"ILLUSTRATIVE  ·  {USCG} PHOTO, 2013", "H1": f"FITZGERALD LIFEBOAT No. 2  ·  {GT}", "H3": "FITZGERALD LIFE RAFT  ·  MBRICKN, CC BY 4.0",
      "H4": "THE BELL OF THE EDMUND FITZGERALD  ·  DEB NYSTROM, CC BY 2.0", "H8": f"THE WRECK  ·  {NTSB}", "R22p1": f"MARINE ACCIDENT REPORT  ·  {NTSB}"}
for _n in range(1, 15): TB[f"V{_n}"] = ILL
def DT(rid): return TB.get(rid) or (CR if rid.startswith("R") else "")
'''
LIFT = {"V9": 0.7, "V10": 0.65, "V2": 0.85}
CAPFIX = {"Macsorley": "McSorley", "McSorely": "McSorley", "McSorleys": "McSorley's", "Avafores": "Avafors", "Avaforce": "Avafors", "Woodward": "Woodard", "Fitz": "Fitz"}
MUSIC = '''    music("Eternity.mp3", 0.0, tl(8), -18); music("Investigations.mp3", tl(8), tl(15), -21); music("Teller of the Tales.mp3", tl(15), tl(22), -21)
    music("Rising Tide.mp3", tl(22), tl(29), -21); music("Industrial Cinematic.mp3", tl(29), tl(39), -21); music("Oppressive Gloom.mp3", tl(39), tl(48), -20)
    music("Rising Tide.mp3", tl(48), tl(54), -20); music("Thunder Dreams.mp3", tl(54), tl(61), -20); music("Investigations.mp3", tl(61), tl(68), -21)
    music("Promises to Keep.mp3", tl(68), DUR, -19)
    loop("waves_rough_sea_loop", 0.0, tl(5), -31); loop("waves_windy_sea_loop", tl(24), tl(48), -34); loop("waves_rough_sea_loop", tl(54), tl(59), -33)
'''
_R = [(8, 0.0), (26, 0.0), (29, 0.0), (32, 0.0), (40, 0.0), (52, 0.0), (53, 0.0)]
EV = [(l, w, "radio_static_crackles", -27) for l, w in _R] + [(0, "gone", "hit_big_cinematic_impact", -16), (1, 0.0, "clock_tick_single", -20), (3, "holding", "hit_cinematic_deep_impact", -18), (4, "none", "hit_horror_drum", -18), (10, "fence", "hit_short_bass", -18),
      (14, "four", "hit_cinematic_deep_impact", -18), (24, "comes", "wind_scary", -26), (26, "both", "hit_short_bass", -18), (30, "down", "hit_short_bass", -18), (34, "allow", "hit_horror_drum", -17), (36, "worst", "ship_hull_creak", -22),
      (40, 0.0, "clock_tick_single", -19), (43, 0.0, "hit_big_cinematic_impact", -16), (45, "last", "hit_cinematic_deep_impact", -17), (49, "nothing", "hit_horror_drum", -17), (51, "none", "hit_short_bass", -18), (53, "nose", "hit_cinematic_deep_impact", -17),
      (56, "goes", "hit_cinematic_deep_impact", -17), (60, 0.0, "hit_short_bass", -18), (61, "cannot", "hit_short_bass", -18), (66, "fast", "hit_cinematic_deep_impact", -17), (68, "rang", "clock_bells_hour", -24), (ENDL, -0.55, "metal_hammer_hit", -17)]
CH = [(0, "Ten minutes before"), (8, "Call 1: a fence rail down"), (15, "The day before"), (22, "The wind turns"), (26, "Call 2: no radar"), (29, "Call 3: the light is out"), (32, "Call 4: not meant to be heard"), (39, "The last call"), (48, "Gone from the radar"),
      (54, "Back into the storm"), (61, "What sank her?"), (68, "The bell")]
