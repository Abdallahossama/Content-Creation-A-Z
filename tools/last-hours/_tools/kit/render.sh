# bash render.sh <key>   6 segments (2 at a time), audio, final master in F:/LastHours_exports
PY="E:/AskHabibiAI/venv-chatterbox/Scripts/python.exe"; export PYTHONUTF8=1; cd "D:/why habibi/_newchannel/_tools/kit"
D=$("$PY" -c "import K; print(K.root('$1'))" | tr -d '\r'); cd "$D"; rm -f build/cseg_*.mp4 seg?.log; "$PY" render_$1.py prep
ok(){ grep -q "seg done $1" seg$1.log 2>/dev/null; }
for try in 1 2 3; do for pair in "0 1 2" "3 4 5"; do for i in $pair; do ok $i || "$PY" render_$1.py seg $i 6 > seg$i.log 2>&1 & done; wait; done; done
for i in 0 1 2 3 4 5; do ok $i || { echo "SEG $i FAILED"; tail -3 seg$i.log; }; done
"$PY" render_$1.py audio > audio.log 2>&1; tail -1 audio.log; "$PY" render_$1.py final 6 > final.log 2>&1; tail -1 final.log
