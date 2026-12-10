# planche réf | montage (snapshots HF) aux mêmes instants reel. usage: snapcmp.py "t1,t2,..." out.jpg   (temps reel = réf-0.65)
import subprocess,sys,os,glob
from PIL import Image,ImageDraw
T=[float(x) for x in sys.argv[1].split(',')]; out=sys.argv[2]
REF='/home/user/Vid-o/raw/ref8/ref.mp4'; tmp='/tmp/claude-0/s/592339190293/scratchpad/snap'
subprocess.run(['rm','-rf',tmp]); os.makedirs(tmp)
subprocess.run(['npx','--yes','hyperframes@0.10.15','snapshot','hf','--at',','.join(map(str,T)),'--no-end','--keep','-o',tmp],capture_output=True)
W,H=222,440; cols=6; S=Image.new('RGB',(cols*(2*W+8),((len(T)+cols-1)//cols)*H),'white'); d=ImageDraw.Draw(S)
for k,t in enumerate(T):
    subprocess.run(f'ffmpeg -v error -y -ss {t+0.65} -i {REF} -frames:v 1 -vf crop=888:1760:0:0,scale={W}:{H} {tmp}/r.png',shell=True)
    nm=f'{tmp}/at-{("%g"%t)}s.png'
    m=Image.open(nm).convert('RGB').resize((990,1760)).crop((51,0,939,1760)).resize((W,H))
    x=(k%cols)*(2*W+8); y=(k//cols)*H
    S.paste(Image.open(f'{tmp}/r.png'),(x,y)); S.paste(m,(x+W,y)); d.text((x+3,y+3),f'{t}',fill='red')
S.save(out,quality=80)
