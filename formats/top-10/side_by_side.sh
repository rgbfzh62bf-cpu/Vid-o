#!/bin/sh
# usage: side_by_side.sh ref.mp4 mine.mp4 out.mp4 [ref_start_s]
# réf à gauche (figée sur sa dernière image si plus courte), version user à droite, son de la version user
ffmpeg -y -ss "${4:-0.54}" -i "$1" -i "$2" -filter_complex \
"[0:v]fps=30,scale=-2:1280,setsar=1,tpad=stop_mode=clone:stop_duration=600,drawtext=text='REF':x=20:y=20:fontsize=40:fontcolor=white:box=1:boxcolor=black@0.5[a];\
[1:v]fps=30,scale=-2:1280,setsar=1,drawtext=text='TOI':x=20:y=20:fontsize=40:fontcolor=white:box=1:boxcolor=black@0.5[b];\
[a][b]hstack=inputs=2:shortest=1[v]" -map "[v]" -map 1:a -c:v libx264 -crf 20 -preset fast -c:a aac "$3"
