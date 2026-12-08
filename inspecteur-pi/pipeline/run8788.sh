set -e
for n in ${EPS:-87 88}; do
  python3 build_e$n.py > /dev/null
  TOT=$(python3 -c "import json;print(round(json.load(open('e${n}_meta.json'))['total']+1,2))")
  sed "s/DUR=[0-9.]*;/DUR=$TOT;/;s/music_e86.wav/music_e$n.wav/" music_e86.py > music_e$n.py
  python3 music_e$n.py
  bash mux_e$n.sh
  python3 -c "import render_e$n as R; R.cover(1.0).convert('RGB').resize((1080,1920)).save('cover_0$n.png')"
  ls -l Enigme_e$n.mp4
  ffprobe -v error -show_entries stream=codec_name,width,height -of csv=p=0 Enigme_e$n.mp4
  ffmpeg -i Enigme_e$n.mp4 -af volumedetect -vn -f null - 2>&1 | grep max_volume
done
