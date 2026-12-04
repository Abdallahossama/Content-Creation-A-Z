ROOT = "D:/why habibi/_newchannel/33_genghis_khan/"
VO = "gk_vo.wav"
ENDL = 205
SHOTS = ROOT + "shots_gk.py"
DOCS = ()
ENDBG = "B24"
NAME = "TheLastHours_33_Genghis_Khan_Full_Story.mp4"
DOC = '''"""The Last Hours #33: Genghis Khan, the full story (funny-documentary format, El Da7ee7 devices, from his Mongols episode).
Otrar 1218 cold open -> HOA analogy -> Temujin's childhood -> Jamukha/Toghrul -> 1206 -> four tricks -> China -> the Shah,
the caravan, the envoys -> Khwarazm war (Bukhara, Nishapur) -> Jebe & Subutai raid -> death 1227 -> empire, Baghdad 1258,
Ain Jalut -> the other column -> plague -> death toll -> 4 reasons -> serious close -> joke lessons.
No woman or girl in any image (miniatures cropped: research/research.md section C); no bodies.
  python render_gk33.py times | qa [t..] | seg i n | audio | final n | all n | chapters"""
'''
TBLOCK = r'''CROP = {"B5": (0.0, 0.0, 1.0, 0.8), "B6": (0.0, 0.0, 1.0, 0.75), "B12": (0.12, 0.0, 1.0, 1.0), "B16": (0.0, 0.0, 1.0, 0.55),
        "B22": (0.0, 0.0, 1.0, 0.75), "B44": (0.0, 0.0, 1.0, 0.75), "B59": (0.1, 0.15, 0.9, 0.85)}
ILL = ""
TB = {}
def DT(rid):
    return ""
'''
LIFT = {}
CAPFIX = {"Jedbehe": "Jebe", "Jebbeh": "Jebe", "Temuqa": "Jamukha", "Jamooka": "Jamukha", "Shia": "Xia", "Kali": "caliph", "Djinn": "Jin", "jinn": "Jin",
          "Filekeeper": "File Keeper", "Tatas": "Tatars", "neighbourhood": "neighborhood", "Otra": "Otrar", "Temoojin": "Temujin", "Bokara": "Bukhara"}
_C = [("Desert City", 0, 4, -18), ("Asian Drums", 4, 8, -20), ("Sneaky Adventure", 8, 17, -22), ("Fluffing a Duck", 17, 23, -23), ("Ishikari Lore", 23, 31, -21),
      ("Teller of the Tales", 31, 36, -21), ("Oppressive Gloom", 36, 42, -21), ("Tabuk", 42, 49, -21), ("Sneaky Adventure", 49, 52, -22), ("Lord of the Land", 52, 59, -21),
      ("Heroic Age", 59, 62, -21), ("Eastern Thought", 62, 70, -22), ("Sneaky Adventure", 70, 78, -22), ("Asian Drums", 78, 83, -20), ("Fluffing a Duck", 83, 87, -23),
      ("Five Armies", 87, 94, -21), ("Heroic Age", 94, 97, -21), ("Dhaka", 97, 105, -21), ("Lord of the Land", 105, 113, -21), ("Sneaky Adventure", 113, 116, -23),
      ("Five Armies", 116, 123, -20), ("Exotic Battle", 123, 130, -20), ("Crusade", 130, 137, -20), ("Curse of the Scarab", 137, 141, -21), ("Heroic Age", 141, 147, -21),
      ("Teller of the Tales", 147, 154, -21), ("Hitman", 154, 157, -21), ("Oppressive Gloom", 157, 165, -19), ("Exotic Battle", 165, 168, -21), ("Eastern Thought", 168, 179, -22),
      ("Crusade", 179, 188, -21), ("Heroic Age", 188, 194, -21), ("Teller of the Tales", 194, 200, -21), ("Fluffing a Duck", 200, 205, -23)]
MUSIC = "".join(f'    music("{n}.mp3", {"0.0" if a == 0 else f"tl({a})"}, tl({b}), {d})\n' for n, a, b, d in _C) + '    music("Promises to Keep.mp3", tl(205), DUR, -19)\n'
EV = [(3, 0.0, "hit_short_bass", -18), (6, "genghis", "hit_big_cinematic_impact", -16), (7, "spoiler", "hit_short_bass", -18), (23, "temujin", "hit_short_bass", -18),
      (35, "kills", "hit_cinematic_deep_impact", -17), (59, "genghis", "hit_big_cinematic_impact", -16), (63, 0.0, "hit_short_bass", -18), (71, 0.0, "hit_short_bass", -18),
      (74, 0.0, "hit_short_bass", -18), (76, 0.0, "hit_short_bass", -18), (94, "1215|twelve", "hit_cinematic_deep_impact", -17), (109, "kills", "hit_cinematic_deep_impact", -17),
      (112, "done", "hit_big_cinematic_impact", -16), (125, 0.0, "hit_big_cinematic_impact", -16), (133, "million", "hit_cinematic_deep_impact", -17),
      (140, "robbery", "hit_short_bass", -18), (150, "dies", "hit_big_cinematic_impact", -16), (160, 0.0, "hit_big_cinematic_impact", -16),
      (161, "million", "hit_cinematic_deep_impact", -17), (164, "blood", "hit_cinematic_deep_impact", -17), (167, "won", "hit_short_bass", -18), (ENDL, -0.55, "metal_hammer_hit", -16)]
CH = [(0, "Otrar, 1218"), (8, "Hero or monster?"), (17, "The neighborhood"), (23, "The boy Temujin"), (42, "Friends and enemies"), (59, "Genghis Khan, 1206"),
      (62, "How he did it"), (78, "China and the walls"), (97, "The Shah and the caravan"), (116, "The war"), (141, "The side quest"), (147, "The end of Genghis"),
      (154, "The empire explodes"), (157, "Baghdad, 1258"), (168, "The other column"), (179, "The plague"), (183, "How many died"), (188, "Four reasons he won"),
      (194, "What the file tells us"), (200, "Lessons")]
