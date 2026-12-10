# retire l'ombre au sol (bas du dessin, pixels clairs). usage: noshadow.py dessin_brut.png out_tone.png frac seuil
import sys,numpy as np,subprocess
from PIL import Image
src,out,frac,th=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
T='/tmp/claude-0/s/133654814114/scratchpad/ns.png'
subprocess.run(['python3','-I','tools/cutout.py',src,T],check=True)
im=np.asarray(Image.open(T)).astype(float); a=im[...,3]
ys=np.where(a.max(1)>40)[0]; y0=int(ys[-1]-(ys[-1]-ys[0])*frac)
lum=im[...,:3].min(2)
m=np.zeros_like(a,bool); m[y0:]=lum[y0:]>th
a[m]=0
from scipy import ndimage
lab,n=ndimage.label(a>40)
if n>1:
    sz=ndimage.sum(a>40,lab,range(1,n+1)); keep=np.isin(lab,[i+1 for i,v in enumerate(sz) if v>0.02*sz.max()]); a[~keep&(a>0)]=0
im[...,3]=a
Image.fromarray(im.astype(np.uint8),'RGBA').save(T)
subprocess.run(['python3','-I','tools/tone.py',T,out],check=True)
im=Image.open(out); b=im.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox(); im.crop(b).save(out)
