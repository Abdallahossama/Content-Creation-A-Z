ROOT = "D:/why habibi/_newchannel/34_whitey_bulger/"
VO = "bulger_vo.wav"
ENDL = 78
SHOTS = ROOT + "shots_bulger.py"
DOCS = tuple(f"E1p{n}" for n in (1, 4, 28, 30, 33, 35, 36, 41, 42, 43, 45, 46, 52, 54, 55, 56, 57, 59, 63, 87)) + ("B1",)
ENDBG = "C6"
NAME = "TheLastHours_34_Whitey_Bulger.mp4"
DOC = '''"""The Last Hours #34: Whitey Bulger's twelve hours at USP Hazelton, 29-30 October 2018, read through the transfer form (DOJ OIG report 23-007).
Never shown or said: injuries, weapon, staff names, time of death. No women. Real images only. Facts: research/research.md.
  python render_bulger34.py times | qa [t..] | seg i n | audio | final n | chapters | prep"""
'''
TBLOCK = r'''CROP = {}
OIG, NPS, NARA, ILL = "DOJ INSPECTOR GENERAL REPORT, DEC 2022", "NATIONAL PARK SERVICE", "NATIONAL ARCHIVES", "ILLUSTRATIVE  ·  PEXELS"
TB = {"A1": "ALCATRAZ, NOV 1959  ·  BUREAU OF PRISONS", "A2": "ATLANTA, JULY 1956  ·  BUREAU OF PRISONS", "A3": "AFTER HIS ARREST, 2011  ·  U.S. MARSHALS", "A4": "1994  ·  FBI",
      "A5": "1983  ·  FBI", "A9": "TEN MOST WANTED NOTICE  ·  FBI", "A10": "LATE 1980s  ·  FBI", "A13": "SURVEILLANCE VIDEO, 1980  ·  FBI RELEASE", "B1": f"TRANSFER ORDER, 27 APR 1962  ·  {NARA}",
      "B17": f"WARDEN'S NOTEBOOK, ALCATRAZ  ·  {NARA}", "C6": f"ALCATRAZ, 1950  ·  {NPS}", "C7": f"THE DOCK, 1938  ·  {NPS}", "C9": f"THE CELL HOUSE  ·  {NPS}", "C1": f"ALCATRAZ, 1960  ·  {NPS}",
      "C14": "D BLOCK, ALCATRAZ  ·  LIBRARY OF CONGRESS", "C15": "A CELL AT ALCATRAZ  ·  LIBRARY OF CONGRESS", "C19": "ALCATRAZ TODAY  ·  dnak, CC BY 2.0", "C20": "ALCATRAZ FROM ABOVE  ·  USDA / USGS",
      "D1": "USP HAZELTON FROM ABOVE  ·  USDA / USGS", "D3": "THE COLEMAN COMPLEX, FLORIDA  ·  USDA / USGS", "D4": "USP HAZELTON  ·  BUREAU OF PRISONS", "D5": "COLEMAN, FLORIDA  ·  BUREAU OF PRISONS",
      "D8": "PRISONER TRANSPORT  ·  U.S. MARSHALS", "F1": "FROM THE AUCTION OF HIS THINGS  ·  U.S. MARSHALS, CC BY 2.0", "F11": "TRIAL EXHIBIT  ·  U.S. DOJ", "F13": "SANTA MONICA FROM ABOVE  ·  USDA / USGS",
      "G1": "SOUTH BOSTON, 1971  ·  CITY OF BOSTON ARCHIVES, CC BY 2.0", "G7": "FEDERAL COURTHOUSE, BOSTON  ·  4300streetcar, CC BY 4.0", "G8": "FEDERAL COURTHOUSE, BOSTON  ·  Danielle Walquist, CC BY 2.0", "G9": "FEDERAL COURTHOUSE, BOSTON"}
for _n in range(1, 17): TB[f"H{_n}"] = ILL
def DT(rid): return OIG if rid.startswith("E1p") else TB.get(rid, "")
'''
LIFT = {"H4": 0.85, "H5": 0.8}
CAPFIX = {"Hazleton": "Hazelton", "Bolger": "Bulger", "Bulgers": "Bulger's", "Geese": "Geas", "Gias": "Geas", "Decologero": "DeCologero", "Mckinnon": "McKinnon", "McKinnan": "McKinnon"}
MUSIC = '''    music("Eternity.mp3", 0.0, tl(8), -18); music("Investigations.mp3", tl(8), tl(17), -21); music("Industrial Cinematic.mp3", tl(17), tl(26), -21)
    music("Rising Tide.mp3", tl(26), tl(36), -20); music("Teller of the Tales.mp3", tl(36), tl(44), -21); music("Investigations.mp3", tl(44), tl(53), -21)
    music("Industrial Cinematic.mp3", tl(53), tl(61), -21); music("Oppressive Gloom.mp3", tl(61), tl(70), -19); music("Rising Tide.mp3", tl(70), tl(76), -21)
    music("Promises to Keep.mp3", tl(76), DUR, -19)
    loop("roomtone_dark_cinematic", tl(61), tl(70), -32)
'''
EV = [(0, "close", "prison_metal_door_close", -16), (1, 0.0, "clock_tick_single", -20), (3, "twelve|12", "hit_cinematic_deep_impact", -18), (5, "patient", "hit_big_cinematic_impact", -17),
      (8, 0.0, "clock_tick_single", -20), (15, "reckoning", "hit_horror_drum", -19), (16, "two|240", "prison_metal_door_close", -18), (18, "denied", "hit_short_bass", -17), (20, "two", "hit_short_bass", -18),
      (22, "denied", "hit_short_bass", -17), (24, "denied", "hit_short_bass", -16), (26, 0.0, "hit_cinematic_deep_impact", -17), (27, "patient", "hit_short_bass", -18), (31, "misleading", "hit_cinematic_deep_impact", -16),
      (33, "nine", "clock_tick_single", -18), (35, "hazelton", "hit_cinematic_deep_impact", -17), (37, 0.0, "hit_big_cinematic_impact", -17), (39, "himself", "locking_door_with_keys", -20),
      (42, "eight|800", "hit_short_bass", -18), (43, "dangerous", "hit_horror_drum", -18), (46, "believe", "hit_short_bass", -18), (49, "last", "camera_classic_click", -18), (51, 0.0, "clock_tick_single", -20),
      (57, "celebrity", "hit_horror_drum", -18), (62, "locked", "gear_metallic_lock", -18), (64, 0.0, "clock_tick_single", -19), (64, "unlock", "gear_metallic_lock", -19), (65, 0.0, "hit_big_cinematic_impact", -15),
      (65, "close", "prison_metal_door_close", -15), (67, 0.0, "clock_tick_single", -20), (68, 0.0, "clock_tick_single", -20), (69, 0.0, "hit_cinematic_deep_impact", -17), (73, "bureaucratic", "hit_short_bass", -17),
      (74, "impossible", "hit_horror_drum", -18), (76, "alcatraz", "hit_cinematic_deep_impact", -17), (ENDL, -0.55, "metal_hammer_hit", -17)]
CH = [(0, "6:19 AM, a cell in West Virginia"), (8, "Monday evening: the van"), (13, "Florida: the first form"), (18, "Three forms, three noes"), (26, "Form number four"), (36, "Alcatraz, 1959"),
      (44, "Don't believe everything you see"), (53, "Who told the inmates?"), (61, "Unit F-1"), (70, "What the file proved"), (76, "Alcatraz or Hazelton")]
