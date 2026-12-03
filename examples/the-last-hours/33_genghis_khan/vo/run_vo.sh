cd "D:/why habibi/_newchannel/33_genghis_khan/vo"; PY="E:/AskHabibiAI/venv-chatterbox/Scripts/python.exe"; export UV_CACHE_DIR="E:/AskHabibiAI/uv-cache"
for k in 1 2 3 4 5 6 7 8; do "$PY" -u vo_v2.py >> vo.log 2>&1; tr '\r' '\n' < vo.log | grep -aq "^WROTE" && break; echo "retry $k"; done
uv run --no-project --with faster-whisper --with soundfile --with numpy python -X utf8 transcribe_lines.py > transcribe.log 2>&1; echo "tr $?"; tail -1 transcribe.log
