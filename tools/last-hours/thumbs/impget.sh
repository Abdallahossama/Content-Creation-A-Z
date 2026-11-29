# name year slug
while read n y s; do
  for v in "" _ver1 _ver2 _ver3 _ver4 _ver5 _ver6 _ver7 _ver8; do
    u="https://www.impawards.com/$y/posters/${s}${v}_xlg.jpg"
    c=$(curl -sL -A "Mozilla/5.0" -o "${n}${v}.jpg" -w "%{http_code} %{content_type}" "$u")
    case "$c" in 200\ image*) echo "$n$v ok";; *) rm -f "${n}${v}.jpg";; esac
    sleep 0.5
  done
done
