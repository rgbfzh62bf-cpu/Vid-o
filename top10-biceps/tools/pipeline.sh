#!/bin/bash
# chaîne complète : coupe -> face cam -> transcription -> overlay -> rendu -> volume
set -e
cd /home/user/Vid-o/top10-biceps
HF="node /home/user/Vid-o/.claude/skills/hyperframes/scripts/plugin-cli.mjs"
python3 -I tools/plan.py | head -1
rm -rf raw/seg; python3 -I tools/render_cam.py
ffprobe -v error -show_entries stream=codec_type,duration -of compact assets/facecam.mp4
python3 -I tools/face_check.py
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 assets/facecam.mp4); echo "{\"duration\": $D}" > meta.json
python3 -I tools/transcribe.py assets/facecam.mp4 cam_words.json > cam_segs.txt 2>/dev/null
python3 -I tools/build_overlay.py | tail -2
$HF check 2>&1 | grep -E "✗" || true
$HF render --quality high -o renders/top10-biceps_raw.mp4 > /dev/null 2>&1
ffmpeg -v error -y -i renders/top10-biceps_raw.mp4 -c:v copy -af "volume=2.8dB,alimiter=limit=0.84:level=false" -ar 48000 -c:a aac -b:a 256k renders/top10-biceps.mp4
ffmpeg -i renders/top10-biceps.mp4 -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
echo DONE
