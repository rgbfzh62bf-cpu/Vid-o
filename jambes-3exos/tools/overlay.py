# superposition réf (rouge) / montage (cyan) aux mêmes instants reel. usage: overlay.py "t1,t2,..." out.jpg [cols]
import subprocess,sys,os
import numpy as np
from PIL import Image,ImageDraw
T=[float(x) for x in sys.argv[1].split(',')]; out=sys.argv[2]; cols=int(sys.argv[3]) if len(sys.argv)>3 else 6
REF='/home/user/Vid-o/raw/ref3/ref.mp4'; tmp='/tmp/claude-0/s/133654814114/scratchpad/ov'
subprocess.run(['rm','-rf',tmp]); os.makedirs(tmp)
subprocess.run(['npx','--yes','hyperframes@0.10.15','snapshot','hf','--at',','.join(map(str,T)),'--no-end','--keep','-o',tmp],capture_output=True)
W,Hh=296,587; S=Image.new('RGB',(cols*W,((len(T)+cols-1)//cols)*Hh),'white'); d=ImageDraw.Draw(S)
for k,t in enumerate(T):
    subprocess.run(f'ffmpeg -v error -y -ss {t+4.4} -i {REF} -frames:v 1 -vf crop=888:1760:0:0 {tmp}/r.png',shell=True)
    r=np.asarray(Image.open(f'{tmp}/r.png').convert('L')).astype(float)
    m=np.asarray(Image.open(f'{tmp}/at-{("%g"%t)}s.png').convert('RGB').resize((990,1760)).crop((51,0,939,1760)).convert('L')).astype(float)
    o=np.dstack([m, r, r])  # ref sombre -> cyan absent... : pixel noir réf = rouge manquant
    o=np.dstack([np.minimum(255,r*0+m), r, r]) 
    im=Image.fromarray(np.dstack([m,r,r]).astype(np.uint8)).resize((W,Hh))
    x=(k%cols)*W; y=(k//cols)*Hh; S.paste(im,(x,y)); d.text((x+3,y+3),f'{t}',fill='black')
S.save(out,quality=85)
