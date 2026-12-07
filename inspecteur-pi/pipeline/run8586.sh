set -e
for n in ${EPS:-85 86}; do
  python3 build_e$n.py > /dev/null
  python3 music_e$n.py
  bash mux_e$n.sh
  python3 -c "import render_e$n as R; R.cover(1.0).convert('RGB').resize((1080,1920)).save('cover_0$n.png')"
  ls -l Enigme_e$n.mp4
  ffprobe -v error -show_entries stream=codec_name,width,height -of csv=p=0 Enigme_e$n.mp4
  ffmpeg -i Enigme_e$n.mp4 -af volumedetect -vn -f null - 2>&1 | grep max_volume
done
