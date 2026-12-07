# planche réf | montage aux mêmes instants. usage: compare.py mine.mp4 out.jpg [décalage_réf=0.75] [t1,t2,...]
import subprocess,sys,os
from PIL import Image,ImageDraw
mine,out=sys.argv[1],sys.argv[2]; OFF=float(sys.argv[3]) if len(sys.argv)>3 else 0.75
REF=os.environ.get('REF','/tmp/claude-0/s/887415861542/scratchpad/ref2/ref.mp4')
T=[float(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else [1.0,3.0,4.6,9.5,12.0,16.0,19.5,25.0,30.0,35.5,40.0,45.0,48.2,51.2,56.5,59.0,62.0,65.0]
tmp='/tmp/claude-0/s/887415861542/scratchpad/cmp'; os.makedirs(tmp,exist_ok=True)
W,H=222,440; cols=6; S=Image.new('RGB',(cols*(2*W+8),((len(T)+cols-1)//cols)*H),'white'); d=ImageDraw.Draw(S)
import json
MAP=os.environ.get('MAP')
if MAP:
    A=json.load(open(MAP)); Rf=json.load(open('ana/anchors_ref.json'))
def mt(t):
    r=t-OFF
    if not MAP: return max(0,r)
    k=max([k for k in Rf if Rf[k]<=r and k!='end'],key=lambda k:Rf[k],default='hook')
    return max(0,A[k]+(r-Rf[k]))
for k,t in enumerate(T):
    subprocess.run(f'ffmpeg -v error -y -ss {t} -i {REF} -frames:v 1 -vf crop=888:1760:0:0,scale={W}:{H} {tmp}/r.png',shell=True)
    subprocess.run(f'ffmpeg -v error -y -ss {mt(t)} -i {mine} -frames:v 1 -vf scale=990:1760,crop=888:1760:51:0,scale={W}:{H} {tmp}/m.png',shell=True)
    x=(k%cols)*(2*W+8); y=(k//cols)*H
    S.paste(Image.open(f'{tmp}/r.png'),(x,y)); S.paste(Image.open(f'{tmp}/m.png'),(x+W,y)); d.text((x+3,y+3),f'{t}',fill='red')
S.save(out,quality=82)
