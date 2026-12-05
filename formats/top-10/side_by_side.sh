#!/bin/sh
# usage: side_by_side.sh ref.mp4 mine.mp4 out.mp4 [ref_start_s]
ffmpeg -y -ss "${4:-0.54}" -i "$1" -i "$2" -filter_complex \
"[0:v]scale=-2:1280,setsar=1,drawtext=text='REF':x=20:y=20:fontsize=40:fontcolor=white:box=1:boxcolor=black@0.5[a];\
[1:v]scale=-2:1280,setsar=1,drawtext=text='TOI':x=20:y=20:fontsize=40:fontcolor=white:box=1:boxcolor=black@0.5[b];\
[a][b]hstack=inputs=2:shortest=1[v]" -map "[v]" -map 1:a? -c:v libx264 -crf 20 -preset fast -c:a aac "$3"
