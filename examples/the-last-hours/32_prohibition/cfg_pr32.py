ROOT = "D:/why habibi/_newchannel/32_prohibition/"
VO = "pr_vo_v2.wav"
ENDL = 200
SHOTS = ROOT + "shots_pr.py"
DOCS = ()
ENDBG = "C5"
NAME = "TheLastHours_32_Prohibition_Full_Story.mp4"
DOC = '''"""The Last Hours #32: Prohibition, the full story (funny-documentary format, El Da7ee7 devices: cold-open sketch, fixed
greeting, office-coffee analogy, heckler lines on Noah cutaways, running gags, 4-reason recap, serious close, joke lessons).
16 Jan 1920 -> Wheeler/Anti-Saloon League -> Volstead Act -> loopholes -> speakeasies -> smuggling -> agents -> Capone ->
St Valentine's Day 1929 -> Frank Wilson / tax case 1931 -> Alcatraz -> repeal 1933. FULL STORY EDIT STANDARD (docs/15).
No woman or girl in any image; no bodies. Facts: research/research.md.
  python render_pr32.py times | qa [t..] | seg i n | audio | final n | all n | chapters"""
'''
TBLOCK = r'''CROP = {}
ILL = ""
TB = {}
def DT(rid):
    return ""
'''
LIFT = {}
CAPFIX = {"Vulstead": "Volstead", "Volsted": "Volstead", "Capoen": "Capone", "Toreo": "Torrio", "Torio": "Torrio", "Cassidy": "Cassiday",
          "McGillicutty": "McGillicuddy", "Kombucha": "kombucha"}
MUSIC = '''    music("Eternity.mp3", 0.0, tl(6), -12)
    music("Maple Leaf Rag.mp3", tl(6), tl(17), -22)
    music("Sidewalk Shade.mp3", tl(17), tl(25), -21)
    music("Sneaky Snitch.mp3", tl(25), tl(41), -21)
    music("Hyperfun.mp3", tl(41), tl(51), -23)
    music("Monkeys Spinning Monkeys.mp3", tl(51), tl(64), -23)
    music("Spy Glass.mp3", tl(64), tl(76), -20)
    music("Hot Swing.mp3", tl(76), tl(82), -22)
    music("Private Eye.mp3", tl(82), tl(84), -20)
    music("Covert Affair.mp3", tl(84), tl(93), -20)
    music("DarxieLand.mp3", tl(93), tl(100), -23)
    music("Investigations.mp3", tl(100), tl(105), -21)
    music("DarxieLand.mp3", tl(105), tl(110), -23)
    music("Overcast.mp3", tl(110), tl(115), -22)
    music("Lobby Time.mp3", tl(115), tl(118), -21)
    music("Deadly Roulette.mp3", tl(118), tl(125), -20)
    music("Covert Affair.mp3", tl(125), tl(127), -20)
    music("Night on the Docks - Trumpet.mp3", tl(127), tl(136), -18)
    music("Private Eye.mp3", tl(136), tl(138), -19)
    music("Night on the Docks - Sax.mp3", tl(138), tl(145), -20)
    music("Private Eye.mp3", tl(145), tl(149), -20)
    music("Sneaky Snitch.mp3", tl(149), tl(155), -21)
    music("Deadly Roulette.mp3", tl(155), tl(159), -19)
    music("Night on the Docks - Sax.mp3", tl(159), tl(162), -20)
    music("Overcast.mp3", tl(162), tl(172), -21)
    music("Hot Swing.mp3", tl(172), tl(181), -22)
    music("Thinking Music.mp3", tl(181), tl(188), -21)
    music("Wallpaper.mp3", tl(188), tl(195), -21)
    music("Lobby Time.mp3", tl(195), tl(200), -21)
    music("Promises to Keep.mp3", tl(200), DUR, -19)
'''
EV = [(2, 0.0, "hit_big_cinematic_impact", -16), (5, "spoiler", "hit_short_bass", -18), (16, "machine", "hit_short_bass", -18), (40, 0.0, "hit_big_cinematic_impact", -16),
      (46, "half", "hit_short_bass", -18), (49, 0.0, "hit_big_cinematic_impact", -16), (63, "recipe", "hit_short_bass", -18), (69, "32", "hit_short_bass", -18),
      (82, "raid", "hit_cinematic_deep_impact", -17), (101, "whopping", "hit_short_bass", -18), (112, "10", "hit_cinematic_deep_impact", -17), (126, "26", "hit_short_bass", -18),
      (131, "billion", "hit_big_cinematic_impact", -16), (138, 0.0, "hit_big_cinematic_impact", -16), (140, "seven", "hit_cinematic_deep_impact", -17),
      (148, "twist", "hit_short_bass", -18), (156, "eleven", "hit_big_cinematic_impact", -16), (158, "taxes", "hit_short_bass", -18), (173, "april", "hit_big_cinematic_impact", -16),
      (178, "over", "hit_cinematic_deep_impact", -17), (191, "thirsty", "hit_cinematic_deep_impact", -17), (ENDL, -0.55, "metal_hammer_hit", -16)]
CH = [(0, "Midnight, 16 January 1920"), (6, "The coffee ban"), (17, "America drank a lot"), (25, "Wayne Wheeler"), (41, "The mustache law"),
      (51, "The holes in the law"), (64, "Speakeasies"), (76, "A night out, 1926"), (84, "Where the booze came from"), (100, "The agents"),
      (118, "Al Capone"), (136, "Valentine's Day, 1929"), (145, "The accountant"), (162, "The turn"), (172, "Beer is back"), (181, "Why it failed"),
      (188, "What the file tells us"), (195, "Lessons")]
