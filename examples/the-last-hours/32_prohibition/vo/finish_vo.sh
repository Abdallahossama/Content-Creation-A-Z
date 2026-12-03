cd "D:/why habibi/_newchannel/32_prohibition/vo"; PY="E:/AskHabibiAI/venv-chatterbox/Scripts/python.exe"; export UV_CACHE_DIR="E:/AskHabibiAI/uv-cache"
for k in 1 2 3 4 5; do "$PY" -u fix_takes.py 140 > fx.log 2>&1; grep -qa FXDONE fx.log && break; echo "retry $k"; done
uv run --no-project --with faster-whisper --with soundfile --with numpy python -X utf8 fix_pick.py > pick2.log 2>&1; echo "pick $?"
"$PY" -u vo_v2.py > asm.log 2>&1; tr '\r' '\n' < asm.log | grep -a "^WROTE"
uv run --no-project --with faster-whisper --with soundfile --with numpy python transcribe_lines.py > transcribe3.log 2>&1; echo "tr3 $?"
