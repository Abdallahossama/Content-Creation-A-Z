cd "D:/why habibi/_newchannel/_tools"; PY="E:/AskHabibiAI/venv-chatterbox/Scripts/python.exe"; R="D:/why habibi/_newchannel/31_cartoon_network/render_cn31.py"
$PY build_render_saddam.py cn31 && $PY patch_cn31.py && $PY patch_toon.py "$R" && $PY patch_audio.py "$R" && $PY patch_faces.py "$R" && $PY patch_caps.py "$R" && $PY patch_numfonts.py "$R"
