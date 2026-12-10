# bandes réf (haut) / montage (bas). usage: strip.py mine.mp4 out.jpg t_reel dur [fps] [offset_mine]
import sys,subprocess
mine,out,t,du=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]); fps=float(sys.argv[5]) if len(sys.argv)>5 else 5
om=float(sys.argv[6]) if len(sys.argv)>6 else 0
n=int(du*fps)
T='/tmp/claude-0/s/133654814114/scratchpad'
subprocess.run(f'ffmpeg -v error -y -ss {t+4.4} -t {du} -i /home/user/Vid-o/raw/ref3/ref.mp4 -vf "fps={fps},crop=888:1760:0:0,scale=111:220,tile={n}x1" -frames:v 1 {T}/r.png',shell=True)
subprocess.run(f'ffmpeg -v error -y -ss {t+om} -t {du} -i {mine} -vf "fps={fps},scale=990:1760,crop=888:1760:51:0,scale=111:220,tile={n}x1" -frames:v 1 {T}/m.png',shell=True)
subprocess.run(f'ffmpeg -v error -y -i {T}/r.png -i {T}/m.png -filter_complex vstack {out}',shell=True)
