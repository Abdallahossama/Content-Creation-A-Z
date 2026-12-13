# bash voice.sh <key>   voice, then whisper QA + word times. Never beside a render.
PY="E:/AskHabibiAI/venv-chatterbox/Scripts/python.exe"; export UV_CACHE_DIR="E:/AskHabibiAI/uv-cache"; cd "D:/why habibi/_newchannel/_tools/kit"
D=$("$PY" -c "import K; print(K.root('$1') + 'vo/')" | tr -d '\r')
for k in 1 2 3 4 5 6; do "$PY" -u vo.py $1 >> "$D/vo.log" 2>&1; tr '\r' '\n' < "$D/vo.log" | tail -3 | grep -aq "^WROTE" && break; echo retry $k; done
uv run --no-project --with faster-whisper --with soundfile --with numpy python -X utf8 hear.py $1 > "$D/hear.log" 2>&1; tail -1 "$D/hear.log"
