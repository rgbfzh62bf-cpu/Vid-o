# bandes réf / montage à fps donné. usage: strip.py mine.mp4 out.jpg key refstart dur [fps]
import sys,json,subprocess,os
from PIL import Image
mine,out,key,rs,du=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]),float(sys.argv[5]); fps=float(sys.argv[6]) if len(sys.argv)>6 else 10
R=json.load(open('ana/anchors_ref.json')); M=json.load(open('ana/anchors.json'))
ms=M[key]+(rs-0.65-R[key])
T='/tmp/claude-0/s/321112687137/scratchpad/st'; os.makedirs(T,exist_ok=True)
subprocess.run(f'ffmpeg -v error -y -ss {rs} -t {du} -i ../ref8/ref.mp4 -vf "fps={fps},crop=888:1760:0:0,scale=111:220,tile={int(du*fps)}x1" -frames:v 1 {T}/r.png',shell=True)
subprocess.run(f'ffmpeg -v error -y -ss {ms} -t {du} -i {mine} -vf "fps={fps},scale=990:1760,crop=888:1760:51:0,scale=111:220,tile={int(du*fps)}x1" -frames:v 1 {T}/m.png',shell=True)
a=Image.open(f'{T}/r.png'); b=Image.open(f'{T}/m.png')
S=Image.new('RGB',(a.width,440),'white'); S.paste(a,(0,0)); S.paste(b,(0,220)); S.save(out); print('mine start',round(ms,2))
