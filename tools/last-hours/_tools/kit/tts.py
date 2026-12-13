"""python tts.py <key>   vo_lines.txt -> vo/vo_tts.txt (speech respellings) + vo/prompt.txt (names for whisper)"""
import re, sys; from K import *
R = {"bulger34": {"Fotios Geas": "Foe-tee-ohs Ghee-us", "DeCologero": "Dee-Colo-jeh-ro", "FBI": "F.B.I.", "unit F one": "unit F-One", "nine oh four": "nine-oh-four"},
     "fitz36": {"Avafors": "Ahva-forss", "NTSB": "N.T.S.B.", "McSorley": "Mick-Sorley", "Mackinac": "Mackinaw"},
     "binladen35": {"CIA": "C.I.A.", "FBI": "F.B.I.", "Abbottabad": "Abbot-a-bad", "Ahmed": "Ahmed"}}
P = {"bulger34": "Whitey Bulger, Hazelton, Coleman, Alcatraz, care level three, Fotios Geas, Paul DeCologero, Sean McKinnon, Inspector General.",
     "fitz36": "Edmund Fitzgerald, Arthur M. Anderson, Captain McSorley, Captain Bernie Cooper, Morgan Clark, Cedric Woodard, Avafors, Whitefish Point, Caribou Island, NTSB, William Clay Ford.",
     "binladen35": "Osama bin Laden, Abbottabad, CIA, compound, al-Kuwaiti, Panetta, Obama, SEALs, Jalalabad, Peshawar."}
k = sys.argv[1]; r = root(k); t = open(r + "vo_lines.txt", encoding="utf-8").read()
for a, b in R[k].items(): t, n = re.subn(re.escape(a), b, t); print(a, n)
assert not re.search(r"\d", t), re.findall(r".*\d.*", t)
open(r + "vo/vo_tts.txt", "w", encoding="utf-8", newline="\n").write(t); open(r + "vo/prompt.txt", "w", encoding="utf-8").write(P[k]); print(len(lines(r + "vo/vo_tts.txt")), "lines")
