#!/usr/bin/env bash
# Uso: make_episode.sh EPISODIO.py PASTA_FALAS "Nome do arquivo final.mp4"
# Faz: timing -> render das cenas em paralelo -> mix -> mp4 final. Rode dentro de uma pasta de trabalho vazia.
set -euo pipefail
K="$(cd "$(dirname "$0")/.." && pwd)"; EP="$(realpath "$1")"; LD="$(realpath "$2")"; OUT="$3"
python3 "$K/scripts/build_timing.py" "$EP" "$LD"
SCENES=$(python3 -c "import math;ns={'math':math};exec(open('$EP',encoding='utf-8').read(),ns);print(' '.join(ns['ORDER']))")
rm -rf scenes; for s in $SCENES; do python3 "$K/scripts/engine.py" "$EP" scene "$s" & done; wait
n=$(ls scenes/*.mp4 | wc -l); [ "$n" -eq "$(echo $SCENES | wc -w)" ] || { echo "faltou cena: $n"; exit 1; }
python3 "$K/scripts/mix_episode.py" "$EP" timing.json "$LD" mix.wav
for f in scenes/[0-9]*.mp4; do echo "file '$PWD/$f'"; done > list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i mix.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
