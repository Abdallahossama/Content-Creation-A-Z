cd "D:/why habibi/_newchannel/_tools"; PY="E:/AskHabibiAI/venv-chatterbox/Scripts/python.exe"; R="D:/why habibi/_newchannel/32_prohibition/render_pr32.py"
$PY build_render_saddam.py pr32 && $PY patch_pr32.py && $PY patch_toon.py "$R" && $PY patch_audio.py "$R" && $PY patch_faces.py "$R" && $PY patch_caps.py "$R" && $PY patch_numfonts.py "$R"
sed -i "s/db - (0 if t0 < 0.5 else 12)/db - (0 if t0 < 0.5 else 0)/" "$R" && grep -c "else 0)" "$R"   # owner 2 Dec: louder, scene-matched music
