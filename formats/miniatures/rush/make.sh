#!/bin/bash
# Miniature kill-make : image du rush (t) -> étalonnage -> recadrage -> fond flouté -> titre cadre couleur
# bash miniature/make.sh <t> <sortie.png> [crop=w:h:x:y en 4K, ratio 992/1832]
set -e; cd "$(dirname "$0")"; H="node /home/user/Vid-o/.claude/skills/hyperframes/scripts/plugin-cli.mjs"
ffmpeg -v error -ss $1 -i "${RUSH:?RUSH=chemin du rush}" -frames:v 1 -vf "colorbalance=rs=-0.03:gs=0.03:bs=-0.01:rm=-0.07:gm=0.04:bm=-0.04:rh=-0.03:gh=0.02:bh=-0.02,eq=brightness=0.03:contrast=1.05:saturation=1.0:gamma=1.08,crop=${3:-1640:3029:280:323}" frame.png -y
python3 -I matte.py   # détourage BiRefNet + matting cheveux + fond flou sans halo
cd /home/user/Vid-o/formats/miniatures && node miniature.js /home/user/Vid-o/kill-make/miniature/photo.png entrainement "PROGRÈS" "tu les tues sans le savoir ?" "$2" 0
