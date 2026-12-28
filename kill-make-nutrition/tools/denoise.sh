#!/bin/bash
# Voix seule, zéro bruit de fond (hotte, frigo, rue) : DeepFilterNet3. bash tools/denoise.sh <rush> -> raw/dn/out/voix.wav
set -e; B=${DF:-/tmp/deep-filter}
[ -x "$B" ] || { curl -sL -o "$B" https://github.com/Rikorose/DeepFilterNet/releases/download/v0.5.6/deep-filter-0.5.6-x86_64-unknown-linux-musl; chmod +x "$B"; }
mkdir -p raw/dn; ffmpeg -v error -y -i "$1" -map 0:a:0 -ac 1 -ar 48000 -c:a pcm_s16le raw/dn/voix.wav
"$B" -D -o raw/dn/out raw/dn/voix.wav
