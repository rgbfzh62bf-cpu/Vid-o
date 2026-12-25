#!/bin/bash
# rendu après tools/snapcaps.py (ne relance PAS build.py, qui écraserait le recalage) ; son -14 LUFS en 2 passes
set -e; cd "$(dirname "$0")"
H="node ../.claude/skills/hyperframes/scripts/plugin-cli.mjs"
$H render --output renders/brut.mp4 > raw/render.log 2>&1 || { tail -20 raw/render.log; exit 1; }
J=$(ffmpeg -i renders/brut.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
g(){ echo "$J" | python3 -c "import sys,json;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -i renders/brut.mp4 -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" -ar 48000 -c:a pcm_s16le raw/step.mov
I=$(ffmpeg -i raw/step.mov -af ebur128 -f null - 2>&1 | grep -oP "I:\s+\K-?[\d.]+(?= LUFS)" | tail -1); G=$(python3 -c "print(round(-14-($I),2))")
ffmpeg -v error -y -i renders/brut.mp4 -i raw/step.mov -map 0:v -map 1:a -c:v libx264 -crf 19 -maxrate 9M -bufsize 18M -preset medium -pix_fmt yuv420p -movflags +faststart -af "volume=${G}dB,alimiter=limit=0.89:level=false" -ar 48000 -c:a aac -b:a 192k renders/top10-triceps-essai.mp4
rm raw/step.mov
ffmpeg -hide_banner -i renders/top10-triceps-essai.mp4 -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1
