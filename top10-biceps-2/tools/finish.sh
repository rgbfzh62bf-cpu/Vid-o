#!/bin/bash
# master.mp4 -> rendu final x1.1, loudnorm 2 passes -14 LUFS
set -e; cd /home/user/Vid-o/top10-biceps-2/renders
ffmpeg -v error -y -i master.mp4 -filter_complex "[0:v]setpts=PTS/1.1,fps=30[v];[0:a]atempo=1.1[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 19 -preset slow -pix_fmt yuv420p -c:a pcm_s16le -ar 48000 fast.mov
J=$(ffmpeg -i fast.mov -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
g(){ echo "$J" | python3 -c "import sys,json;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -i fast.mov -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" -ar 48000 -c:a pcm_s16le step.mov
I=$(ffmpeg -i step.mov -af ebur128 -f null - 2>&1 | grep -oP "I:\s+\K-?[\d.]+(?= LUFS)" | tail -1)
G=$(python3 -c "print(round(-14-($I),2))")
ffmpeg -v error -y -i step.mov -c:v copy -af "volume=${G}dB,alimiter=limit=0.89:level=false" -ar 48000 -c:a aac -b:a 192k -movflags +faststart "$1"
rm fast.mov step.mov
