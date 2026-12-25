#!/bin/bash
# usage : ./run.sh <facecam.mp4 propre du 10/12, 127,7 s (assets/facecam.mp4 d'origine)>  -> renders/top10-triceps-essai.mp4 + raw/planche.jpg
set -e; cd "$(dirname "$0")"; mkdir -p raw renders
H="node ../.claude/skills/hyperframes/scripts/plugin-cli.mjs"
python3 tools/recut.py "$1"; python3 tools/build.py
$H render --output renders/brut.mp4 > raw/render.log 2>&1 || { tail -20 raw/render.log; exit 1; }
G=$(ffmpeg -hide_banner -i renders/brut.mp4 -af ebur128 -f null - 2>&1 | awk '/I:/{v=$2} END{print -14-v}')
ffmpeg -v error -y -i renders/brut.mp4 -c:v libx264 -crf 19 -maxrate 9M -bufsize 18M -preset medium -pix_fmt yuv420p -movflags +faststart -af "volume=${G}dB,alimiter=limit=0.84:level=false,volume=0.5dB,alimiter=limit=0.84:level=false" -ar 48000 -c:a aac -b:a 192k renders/top10-triceps-essai.mp4
ffmpeg -v error -y -i renders/top10-triceps-essai.mp4 -vf "fps=1/5,scale=270:-1,tile=8x2" -frames:v 1 raw/planche.jpg
ffmpeg -v error -y -ss "${MINI:-1.2}" -i assets/facecam.mp4 -frames:v 1 raw/mini.png; node tools/miniature.cjs
ffprobe -v error -show_entries format=duration,size -of csv=p=0 renders/top10-triceps-essai.mp4
