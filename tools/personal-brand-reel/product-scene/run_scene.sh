cd "D:/personal brand/07_workspace/batch_nov25/anim"
rm -rf f_qy_scene
for s in 0 70 140 210 280 350; do e=$((s+69)); [ $e -gt 414 ] && e=414
  L=$(seq -s, $s $e); timeout 1200 node render.js qy_scene.html f_qy_scene 13.84 1080 1920 $L | tail -1
done
B=$(node badf.js f_qy_scene); echo bad=$B
if [ -n "$B" ]; then L=$(node -e "const b='$B'.split(',').map(Number);console.log([...new Set(b.flatMap(x=>[x-1,x,x+1]))].join(','))"); node render.js qy_scene.html f_qy_scene 13.84 1080 1920 $L | tail -1; echo bad2=$(node badf.js f_qy_scene); fi
ls f_qy_scene/*.png | wc -l
ffmpeg -v error -y -framerate 30 -i f_qy_scene/f%04d.png -c:v qtrle -pix_fmt argb qy_scene.mov
cd ..; timeout 900 node pass2.js qyas qy_scene 11.693 "D:/personal brand/07_workspace/batch_nov25/qyas/qyas_candidate.mp4" > qyas/pass2.log 2>&1; echo pass2 rc $?
