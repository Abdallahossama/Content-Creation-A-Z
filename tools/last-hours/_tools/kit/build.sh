# bash build.sh <key> "<FILE label>"   cfg_<key>.py + shots -> patched render
set -e; T="D:/why habibi/_newchannel/_tools"; PY="E:/AskHabibiAI/venv-chatterbox/Scripts/python.exe"; export PYTHONUTF8=1; cd "$T"
R=$("$PY" -c "import sys; sys.path.insert(0,'kit'); import K; print(K.root('$1') + 'render_$1.py')" | tr -d '\r')
"$PY" build_render_saddam.py $1; "$PY" patch_doc.py "$R" $1 "$2"; "$PY" patch_audio.py "$R"; "$PY" patch_faces.py "$R"; "$PY" patch_caps.py "$R"
sed -i "s/db - (0 if t0 < 0.5 else 12)/db/" "$R"
"$PY" patch_tcard.py "$R"
"$PY" patch_docfade.py "$R"

"$PY" patch_doccap.py "$R"
