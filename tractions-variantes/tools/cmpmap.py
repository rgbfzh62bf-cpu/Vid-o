# planche réf | rendu (voix user) aux instants correspondants via ancres. usage: cmpmap.py rendu.mp4 out.jpg "r1,r2,..." (temps reel réf)
import subprocess,sys,os,json
from PIL import Image,ImageDraw
mine,out=sys.argv[1],sys.argv[2]; T=[float(x) for x in sys.argv[3].split(',')]
A=json.load(open('ana/anchors.json')); R=json.load(open('ana/anchors_ref.json'))
REF='/home/user/Vid-o/ref8/ref.mp4'; tmp='/tmp/claude-0/s/321112687137/scratchpad/cm'; os.makedirs(tmp,exist_ok=True)
def mt(r):
    k=max([k for k in R if R[k]<=r and k!='end'],key=lambda k:R[k],default='hook'); return max(0,A[k]+(r-R[k]))
W,H=222,440; cols=6; S=Image.new('RGB',(cols*(2*W+8),((len(T)+cols-1)//cols)*H),'white'); d=ImageDraw.Draw(S)
for k,t in enumerate(T):
    subprocess.run(f'ffmpeg -v error -y -ss {t+0.65} -i {REF} -frames:v 1 -vf crop=888:1760:0:0,scale={W}:{H} {tmp}/r.png',shell=True)
    subprocess.run(f'ffmpeg -v error -y -ss {mt(t)} -i {mine} -frames:v 1 -vf scale=990:1760,crop=888:1760:51:0,scale={W}:{H} {tmp}/m.png',shell=True)
    x=(k%cols)*(2*W+8); y=(k//cols)*H
    S.paste(Image.open(f'{tmp}/r.png'),(x,y)); S.paste(Image.open(f'{tmp}/m.png'),(x+W,y)); d.text((x+3,y+3),f'{t}',fill='red')
S.save(out,quality=80)
