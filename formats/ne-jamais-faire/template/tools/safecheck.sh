#!/bin/sh
# Image de contrôle zones sûres Reel ouvert (x 60–950, y 220–1500) + grille 3:4 (y 240–1680). Usage: safecheck.sh video.mp4 temps sortie.png
ffmpeg -v error -y -ss "$2" -i "$1" -frames:v 1 -vf "drawbox=x=60:y=220:w=890:h=1280:color=cyan@0.9:t=4,drawbox=x=0:y=240:w=1080:h=1440:color=yellow@0.6:t=3,drawbox=x=0:y=0:w=1080:h=220:color=red@0.25:t=fill,drawbox=x=0:y=1500:w=1080:h=420:color=red@0.25:t=fill,drawbox=x=950:y=220:w=130:h=1280:color=red@0.25:t=fill,scale=540:-1" "$3"
