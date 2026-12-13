ROOT = "D:/why habibi/_newchannel/35_bin_laden_house/"
VO = "binladen_vo.wav"
ENDL = 67
SHOTS = ROOT + "shots_house.py"
DOCS = ("D3p3",)
ENDBG = "H7"
NAME = "TheLastHours_35_Bin_Laden_House.mp4"
DOC = '''"""The Last Hours #35: the house in Abbottabad, read clue by clue, and the night of 1-2 May 2011. US government releases + CC photos.
Never shown: bodies, propaganda, any woman (Situation Room photos only in the checked men-only crops). Facts: research/research.md.
  python render_binladen35.py times | qa [t..] | seg i n | audio | final n | chapters | prep"""
'''
TBLOCK = r'''CROP = {}
CIA, WH, DOD, ILL = "CIA", "OFFICIAL WHITE HOUSE PHOTO", "U.S. DEPARTMENT OF DEFENSE", "ILLUSTRATIVE  ·  PEXELS"
HM, SQ = "c. 1997-98  ·  HAMID MIR, CC BY-SA 3.0", "THE REAL HOUSE, 4 MAY 2011  ·  SAJJAD ALI QURESHI"
TB = {"H1": SQ + ", CC BY 2.0", "H2": SQ + ", CC BY-SA 2.0", "H3": f"FROM ABOVE, 2011  ·  {CIA}", "H4": f"FROM ABOVE, 2005  ·  {CIA}", "H5": f"THE NEIGHBORHOOD  ·  {CIA}", "H6": f"OFFICIAL DIAGRAM, 2011  ·  {DOD}",
      "H7": f"SCALE MODEL  ·  {CIA}", "H8": f"SCALE MODEL  ·  {CIA}", "H9": f"THE MODEL, CIA MUSEUM  ·  {CIA}", "H11": f"SCALE MODEL FROM ABOVE  ·  {CIA}", "H12": f"SCALE MODEL  ·  {CIA}", "H13": f"A BRICK FROM THE HOUSE  ·  {CIA} MUSEUM",
      "A2": "ABBOTTABAD, 2016  ·  WASIM 5560, CC BY-SA 4.0", "B2": f"REWARD LEAFLET, NOV 2001  ·  {DOD}", "B3": HM, "P1": f"THE SITUATION ROOM, 1 MAY 2011  ·  {WH}", "P2": f"1 MAY 2011  ·  {WH}", "P3": f"1 MAY 2011  ·  {WH}", "P7": f"NIGHT OF 1 MAY 2011  ·  {WH}", "P13": f"LEON PANETTA, 1 MAY 2011  ·  {CIA}", "P14": f"LEON PANETTA, 1 MAY 2011  ·  {CIA}", "P15": f"LEON PANETTA, 1 MAY 2011  ·  {CIA}",
      "C1": "CIA HEADQUARTERS  ·  CAROL M. HIGHSMITH / LIBRARY OF CONGRESS", "C2": f"CIA HEADQUARTERS  ·  {CIA}", "C5": "NATIONAL GEOSPATIAL-INTELLIGENCE AGENCY", "C7": "ILLUSTRATIVE  ·  U.S. SPACE FORCE PHOTO", "C9": "THE WHITE HOUSE, MAY 2011  ·  ROB YOUNG, CC BY 2.0",
      "C10": "WASHINGTON FROM SPACE, 2010  ·  NASA", "N1": "MH-47 IN AFGHANISTAN, APR 2011  ·  U.S. ARMY", "N2": "ILLUSTRATIVE  ·  U.S. MARINE CORPS PHOTO", "N3": "ILLUSTRATIVE  ·  U.S. ARMY PHOTO", "N5": "MH-60M, 2011  ·  U.S. ARMY", "N10": "TRAINING, 2012  ·  U.S. NAVY", "N11": "TRAINING, 2012  ·  U.S. NAVY",
      "D3p3": "LETTERS FROM ABBOTTABAD  ·  COMBATING TERRORISM CENTER, WEST POINT", "V1": "1 MAY 2011  ·  THE WHITE HOUSE"}
for _n in range(1, 31): TB[f"E{_n}"] = ILL
def DT(rid): return TB.get(rid, "")
'''
LIFT = {"E14": 0.8, "E22": 0.75, "E4": 0.8}
CAPFIX = {"Abbotabad": "Abbottabad", "Abadabad": "Abbottabad", "Abbottobad": "Abbottabad", "Bin": "bin", "Afredi": "Afridi", "Sohaib": "Sohaib", "Athar's": "Athar's", "Ather": "Athar", "Ather's": "Athar's", "neighbours": "neighbors", "neighbourhood": "neighborhood", "Shaqil": "Shakil", "1.51": "1:51", "12.35.": "12:35.", "12.39.": "12:39.", "12.58": "12:58", (5, "start"): "started", (53, "reached"): "reach", (63, "4"): "four", (66, "hut,"): "hat,", "colour": "color"}
MUSIC = '''    music("Eternity.mp3", 0.0, tl(7), -18); music("Investigations.mp3", tl(7), tl(14), -21); music("SCP-x5x.mp3", tl(14), tl(22), -21)
    music("Teller of the Tales.mp3", tl(22), tl(31), -21); music("Industrial Cinematic.mp3", tl(31), tl(40), -21); music("Investigations.mp3", tl(40), tl(46), -21)
    music("Rising Tide.mp3", tl(46), tl(52), -20); music("Oppressive Gloom.mp3", tl(52), tl(55), -19); music("Thunder Dreams.mp3", tl(55), tl(61), -20)
    music("Teller of the Tales.mp3", tl(61), tl(66), -21); music("Promises to Keep.mp3", tl(66), DUR, -19)
    loop("helicopter_far_away", tl(47), tl(50), -32)
'''
EV = [(0, 0.0, "telephone_old_ring", -24), (2, "osama", "hit_big_cinematic_impact", -16), (6, "answer", "hit_cinematic_deep_impact", -18), (12, "fortress", "metal_hammer_hit", -18), (14, 0.0, "hit_short_bass", -18), (15, 0.0, "hit_short_bass", -18),
      (16, 0.0, "hit_short_bass", -18), (18, 0.0, "hit_horror_drum", -18), (19, 0.0, "hit_short_bass", -18), (20, 0.0, "hit_short_bass", -18), (21, "pacer", "hit_horror_drum", -18), (23, "four", "hit_short_bass", -18),
      (27, "cowboy|hat", "hit_short_bass", -19), (30, "uncle", "hit_cinematic_deep_impact", -17), (33, "fifty-five|55|fifty", "hit_short_bass", -18), (40, 0.0, "telephone_old_ring", -27), (45, "anyway", "hit_cinematic_deep_impact", -17),
      (46, 0.0, "clock_tick_single", -19), (48, 0.0, "clock_tick_single", -19), (48, "fall", "hit_big_cinematic_impact", -15), (52, 0.0, "clock_tick_single", -19), (53, 0.0, "clock_tick_single", -19), (53, "osama", "hit_cinematic_deep_impact", -15),
      (55, 0.0, "clock_tick_single", -19), (58, "bang", "thunder_deep_rumble", -17), (59, 0.0, "clock_tick_single", -19), (61, "knocked", "hit_big_cinematic_impact", -16), (64, "lack", "hit_horror_drum", -19), (66, "normal", "hit_cinematic_deep_impact", -17), (ENDL, -0.55, "metal_hammer_hit", -17)]
CH = [(0, "A phone rings in Abbottabad"), (7, "The courier"), (14, "Five clues"), (22, "Four meters and a cowboy hat"), (31, "Not one iota of evidence"), (40, "The phone call"), (46, "The night of May 1"), (55, "The man who tweeted it"), (61, "What happened to the house")]
