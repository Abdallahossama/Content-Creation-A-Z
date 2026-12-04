cd "D:/why habibi/_newchannel/33_genghis_khan"; PY="E:/AskHabibiAI/venv-chatterbox/Scripts/python.exe"; rm -f build/cseg_*.mp4
ok(){ grep -q "seg done $1" seg$1.log 2>/dev/null; }
for try in 1 2 3; do for pair in "0 1" "2 3" "4 5"; do for i in $pair; do ok $i || "$PY" render_gk33.py seg $i 6 > seg$i.log 2>&1 & done; wait; done; done
for i in 0 1 2 3 4 5; do ok $i || echo "SEG $i FAILED"; done
"$PY" render_gk33.py audio > audio.log 2>&1; tail -1 audio.log; "$PY" render_gk33.py final 6 > final.log 2>&1; tail -1 final.log
