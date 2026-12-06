#!/bin/bash
# Monta o vídeo-base (sem overlays) da amostra Chef Lia - Pudim
set -e
cd /home/claude/ep3
mkdir -p seg
F=30
V="fps=$F,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,format=yuv420p"
enc="-c:v libx264 -preset veryfast -crf 18 -an"

# Ken Burns em still: $1 img, $2 dur, $3 z0, $4 z1, $5 out
kb(){
  N=$(python3 -c "print(round($2*$F))")
  ffmpeg -v error -y -loop 1 -i "$1" -vf "scale=2160:3840,zoompan=z='$3+($4-$3)*on/$N':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=$N:s=1080x1920:fps=$F,setsar=1,format=yuv420p" -frames:v $N $enc "$5"
}
# clipe com duração alvo (corta ou congela o fim), velocidade $3
clip(){
  ffmpeg -v error -y -i "$1" -vf "setpts=$3*PTS,$V,tpad=stop_mode=clone:stop_duration=10" -t $2 $enc "$4"
}

kb img/c1.png 4.0 1.10 1.0 seg/b1.mp4
clip vid/v1.mp4 6.3 1.0 seg/b2.mp4
kb img/c2.png 4.8 1.0 1.08 seg/c.mp4
clip vid/v3.mp4 5.8 1.0 seg/d.mp4
clip vid/v4.mp4 6.6 1.05 seg/e.mp4
kb img/c5.png 7.7 1.0 1.10 seg/f.mp4
kb img/c6.png 2.5 1.10 1.0 seg/g1.mp4
clip vid/v6.mp4 6.1 1.0 seg/g2.mp4
kb img/c6.png 3.5 1.0 1.06 seg/i.mp4
# intro: 0–7.4  (clipe falando começa em 0)
ffmpeg -v error -y -i vid/lia_intro.mp4 -vf "$V,tpad=stop_mode=clone:stop_duration=10" -t 7.4 $enc seg/a.mp4
# outro: 51.2–59.25 ; fala começa em 51.37 => 0.17s congelado antes
ffmpeg -v error -y -i vid/lia_outro.mp4 -vf "$V,tpad=start_mode=clone:start_duration=0.17:stop_mode=clone:stop_duration=10" -t 8.05 $enc seg/h.mp4

: > seg/list.txt
for s in a b1 b2 c d e f g1 g2 h i; do echo "file '$s.mp4'" >> seg/list.txt; done
ffmpeg -v error -y -f concat -safe 0 -i seg/list.txt -c copy base.mp4
ffprobe -v 0 -show_entries format=duration -of csv=p=0 base.mp4
