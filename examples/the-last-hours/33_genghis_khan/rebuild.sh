cd "D:/why habibi/_newchannel/_tools"; PY="E:/AskHabibiAI/venv-chatterbox/Scripts/python.exe"; R="D:/why habibi/_newchannel/33_genghis_khan/render_gk33.py"
$PY build_render_saddam.py gk33 && $PY patch_gk33.py && $PY patch_toon.py "$R" && $PY patch_audio.py "$R" && $PY patch_faces.py "$R" && $PY patch_caps.py "$R" && $PY patch_numfonts.py "$R"
sed -i "s/db - (0 if t0 < 0.5 else 12)/db - (0 if t0 < 0.5 else 0)/" "$R" && grep -c "else 0)" "$R"
sed -i "s/b - a >= int(0.3 \* VSR)/b - a >= int(0.1 * VSR)/" "D:/why habibi/_newchannel/33_genghis_khan/render_gk33.py"
