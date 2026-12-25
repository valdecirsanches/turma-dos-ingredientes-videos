#!/usr/bin/env bash
# Uso: make_episode.sh EPISODIO.json voz.mp3 "Planeta Eletrico AAAA-MM-DD"
# Gera, na pasta atual: <nome>.mp4 (1080p, arquivo do usuário) e <nome>_up.mp4 (720p, < 3,8 MB, para enviar ao Metricool)
set -euo pipefail
S="$(cd "$(dirname "$0")" && pwd)"; ROOT="$(dirname "$S")"
EP="$1"; VOZ="$2"; NAME="$3"
N=$(python3 -c "import json,sys;print(len(json.load(open(sys.argv[1]))['segments']))" "$EP")
mkdir -p raw falas
python3 "$S/split_lines.py" "$VOZ" "$N" raw/s_
for ((i=0;i<N;i++)); do ffmpeg -y -loglevel error -i raw/s_$i.wav -af atempo=1.06 falas/s_$i.wav; done
python3 - "$N" <<'EOF'
import json,subprocess,sys
n=int(sys.argv[1]); segs=[]
for i in range(n):
    d=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"falas/s_{i}.wav"],capture_output=True,text=True).stdout)
    pre=0.35 if i>0 else 0.25; post=0.45 if i<n-1 else 1.6
    segs.append({"T":round(pre+d+post,3),"voice_start":pre,"voice_dur":round(d,3)})
json.dump({"segments":segs},open("timing.json","w"),indent=1)
print("durações:", [s["voice_dur"] for s in segs], "total:", round(sum(s["T"] for s in segs),1), "s")
EOF
python3 -I "$S/render.py" "$EP" timing.json video.mp4
python3 -I "$S/mix.py" timing.json falas "$ROOT/assets/music.mp3" video.mp4 "$NAME.mp4"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$NAME.mp4")
VB=$(python3 -c "print(int(3.55e6*8/$D/1000-56))")
ffmpeg -y -v error -i "$NAME.mp4" -vf scale=720:1280:flags=lanczos -c:v libx264 -preset slow -tune animation -b:v ${VB}k -pass 1 -passlogfile p2 -an -f null /dev/null
ffmpeg -y -v error -i "$NAME.mp4" -vf scale=720:1280:flags=lanczos -c:v libx264 -preset slow -tune animation -b:v ${VB}k -pass 2 -passlogfile p2 -c:a aac -b:a 48k -movflags +faststart "${NAME// /_}_up.mp4"
ls -la "$NAME.mp4" "${NAME// /_}_up.mp4"
