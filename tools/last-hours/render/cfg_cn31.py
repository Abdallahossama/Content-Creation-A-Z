ROOT = "D:/why habibi/_newchannel/31_cartoon_network/"
VO = "cn_vo_chatterbox.wav"
ENDL = 193
SHOTS = ROOT + "shots_cn.py"
DOCS = ()
ENDBG = "C2"
NAME = "TheLastHours_31_Cartoon_Network_Rise_and_Fall.mp4"
DOC = '''"""The Last Hours #31: Cartoon Network, rise and fall (Boston LED scare 31 Jan 2007 -> Ted Turner, MGM library 1986 ->
Hanna-Barbera $320M 1991 -> on air 1 Oct 1992 -> Cartoon Cartoons, Adult Swim -> CN Real -> Adventure Time -> cord cutting ->
WBD cuts 2022 -> Skydance 2026, Ted Turner dies 6 May 2026). FULL STORY EDIT STANDARD (docs/15): posters/logos at every mention,
face guard, Montserrat captions, Luckiest Guy numbers, calm short hook music. No woman or girl in any image. Facts: research/research.md.
  python render_cn31.py times | qa [t..] | seg i n | audio | final n | all n | chapters"""
'''
TBLOCK = r'''CROP = {}
ILL = ""
TB = {}
def DT(rid):
    return ""
'''
LIFT = {"E16": 0.7, "E15": 0.75, "E1": 0.8, "E2": 0.8, "E27": 0.75, "E6": 0.7, "E7": 0.7, "E3": 0.75, "E4": 0.8}
CAPFIX = {"Mainenay": "Menino", "Menino": "Menino", "Lazar": "Lazzo", "Hannah": "Hanna", "Barbara": "Barbera", "Zaslav,": "Zaslav,", "Zazlav": "Zaslav",
          "Mooninite": "Mooninite", "Toonami": "Toonami", "Tunami": "Toonami", "Seibert": "Seibert", "Snider": "Snyder", "Pendleton": "Pendleton"}
MUSIC = '''    music("Eternity.mp3", 0.0, tl(3), -12); music("Marty Gots a Plan.mp3", tl(3), tl(35), -18)
    music("Inspired.mp3", tl(35), tl(53), -19); music("Dream Culture.mp3", tl(53), tl(62), -19); music("Vibing Over Venus.mp3", tl(62), tl(75), -18)
    music("Daily Beetle.mp3", tl(75), tl(88), -18); music("Overcast.mp3", tl(88), tl(98), -19); music("Late Night Radio.mp3", tl(98), tl(108), -18)
    music("Marty Gots a Plan.mp3", tl(108), tl(118), -18); music("Inspired.mp3", tl(118), tl(131), -19); music("Wallpaper.mp3", tl(131), tl(151), -19)
    music("Industrial Cinematic.mp3", tl(151), tl(162), -18); music("Overcast.mp3", tl(162), tl(176), -19); music("Stay the Course.mp3", tl(176), tl(184), -18)
    music("Eternity.mp3", tl(184), tl(188), -19); music("Promises to Keep.mp3", tl(188), DUR, -17)
'''
EV = [(1, 0.0, "hit_big_cinematic_impact", -16), (5, "closed", "hit_short_bass", -18), (16, "never", "hit_cinematic_deep_impact", -17), (28, "2", "hit_short_bass", -18),
      (29, 0.0, "hit_short_bass", -18), (40, "cnn", "hit_short_bass", -18), (43, "billion", "hit_big_cinematic_impact", -16), (46, "gone", "hit_cinematic_deep_impact", -17),
      (58, "320", "hit_short_bass", -18), (67, 0.0, "hit_big_cinematic_impact", -16), (82, "dexter", "hit_short_bass", -18), (94, "8", "hit_cinematic_deep_impact", -16),
      (100, 0.0, "hit_big_cinematic_impact", -16), (116, "gone", "hit_short_bass", -18), (124, "adventure", "hit_big_cinematic_impact", -16), (128, "100", "hit_short_bass", -18),
      (144, "43", "hit_short_bass", -18), (151, "big", "hit_cinematic_deep_impact", -16), (159, "34", "hit_cinematic_deep_impact", -16), (164, "trending", "hit_short_bass", -18),
      (175, "81", "hit_big_cinematic_impact", -16), (177, "nickelodeon", "hit_cinematic_deep_impact", -16), (186, "died", "sweep_terror_darkness", -25), (ENDL, -0.55, "metal_hammer_hit", -16)]
CH = [(0, "Boston, 2007"), (35, "Ted Turner"), (42, "The MGM library"), (53, "Hanna-Barbera"), (62, "On air: 1992"), (75, "Cartoon Cartoons"),
      (88, "Time Warner and AOL"), (98, "Adult Swim"), (108, "CN Real"), (118, "Adventure Time"), (131, "Cord cutting"), (151, "The studio cuts"),
      (162, "#RIPCartoonNetwork"), (168, "Skydance"), (184, "Ted Turner"), (188, "What the files can tell you")]
