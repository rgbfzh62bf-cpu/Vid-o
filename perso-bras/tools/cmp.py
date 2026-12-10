# planche réf | montage aux mêmes instants (temps RÉF reel ; montage à T(t)). usage: cmp.py "t1,t2,..." out.jpg [mine:t,...]
import subprocess,sys,os,json,bisect
from PIL import Image,ImageDraw
sys.path.insert(0,'tools')
PW=json.load(open('ana/warp.json')); RX=[a for a,b in PW]; MX=[b for a,b in PW]
def T(t):
    i=bisect.bisect_right(RX,t)-1
    if i>=len(RX)-1: return MX[-1]+(t-RX[-1])
    a0,a1,b0,b1=RX[i],RX[i+1],MX[i],MX[i+1]; return b0+(t-a0)*(b1-b0)/max(a1-a0,1e-3)
TS=[float(x) for x in sys.argv[1].split(',')]; out=sys.argv[2]
MT=[round(T(t),2) for t in TS]
tmp='/tmp/claude-0/s/602360946911/scratchpad/snap'; subprocess.run(['rm','-rf',tmp]); os.makedirs(tmp)
r=subprocess.run(['node','/home/user/Vid-o/.claude/skills/hyperframes/scripts/plugin-cli.mjs','snapshot','hf','--at',','.join(map(str,MT)),'-o',tmp],capture_output=True,text=True)
W,H=222,440; cols=6; S=Image.new('RGB',(cols*(2*W+8),((len(TS)+cols-1)//cols)*H),'white'); d=ImageDraw.Draw(S)
fs=sorted(os.listdir(tmp))
for k,t in enumerate(TS):
    subprocess.run(f'ffmpeg -v error -y -ss {t+0.8} -i /home/user/Vid-o/raw/ref9/ref.mp4 -frames:v 1 -vf crop=888:1760:0:0,scale={W}:{H} {tmp}/r.png',shell=True)
    pngs=[f for f in os.listdir(tmp) if f.endswith('.png') and f!='r.png']
    nm=min(pngs,key=lambda f:abs(float(f.split('at-')[1].rstrip('s.png'))-MT[k])) if pngs else None
    x=(k%cols)*(2*W+8); y=(k//cols)*H
    S.paste(Image.open(f'{tmp}/r.png'),(x,y))
    if nm: S.paste(Image.open(f'{tmp}/{nm}').convert('RGB').resize((990,1760)).crop((51,0,939,1760)).resize((W,H)),(x+W,y))
    d.text((x+3,y+3),f'{t}',fill='red')
S.save(out,quality=80); print(r.stdout[-300:],r.stderr[-300:])
