S=/tmp/claude-0/s/183252458597/scratchpad; n=$1; src=$S/src/$2.mp4; cd $S/w/$n
f=$(ffprobe -v error -select_streams v -show_entries stream=r_frame_rate -of csv=p=0 $src)
node /home/user/Vid-o/.claude/skills/hyperframes/scripts/plugin-cli.mjs render -q delivery -w 2 -f $f --sdr -o $S/r/$n.mp4 > $S/r/$n.log 2>&1 || { echo "$n ECHEC"; tail -5 $S/r/$n.log; exit; }
# son d'origine recopie tel quel (meme voix, meme musique, meme volume)
ffmpeg -v error -y -i $S/r/$n.mp4 -i $src -map 0:v -map 1:a -c copy -movflags +faststart $S/out/$n.mp4
echo "$n $f rendu=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $S/r/$n.mp4) src=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $src) $(du -h $S/out/$n.mp4|cut -f1)"
