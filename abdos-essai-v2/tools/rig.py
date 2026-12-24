# Anime les dessins existants par déformation (aucune image générée) -> hf/assets/rig/<nom>_NN.webp
# usage (dans abdos-essai-v2) : python3 tools/rig.py tools/dead_hang.png
import sys,os,numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates
OUT='hf/assets/rig';os.makedirs(OUT,exist_ok=True);C='hf/assets/cut/'
def sm(x,a,b): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def load(p):
    a=np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)/255; a=a.copy(); a[...,:3]*=a[...,3:]; return a
def warp(a,sx,sy):
    o=np.dstack([map_coordinates(a[...,k],[sy,sx],order=1,mode='constant') for k in range(4)])
    al=np.maximum(o[...,3:],1e-4); o[...,:3]=np.where(o[...,3:]>1e-3,o[...,:3]/al,0); return Image.fromarray((np.clip(o,0,1)*255).astype(np.uint8),'RGBA')
def grid(a): return np.meshgrid(np.arange(a.shape[1],dtype=np.float32),np.arange(a.shape[0],dtype=np.float32))
def noshadow(a,y0):  # retire l'ombre claire au sol
    al=np.maximum(a[...,3],1e-3); lum=a[...,:3].min(2)/al; yy=np.arange(a.shape[0])[:,None]
    m=(lum>.70)&(yy>y0); b=a.copy(); b[m]=0; return b
def shadow(im,cx,cy,w,h):
    x,y=np.meshgrid(np.arange(im.width),np.arange(im.height)); r=((x-cx)/w)**2+((y-cy)/h)**2
    s=np.zeros((im.height,im.width,4),np.uint8); s[...,3]=(np.clip(1-r,0,1)*70).astype(np.uint8); b=Image.fromarray(s,'RGBA'); b.alpha_composite(im); return b
N=16
a=noshadow(load(C+'08_plank_up.png'),770)[:880]; x,y=grid(a)
f=sm(x,120,430)*(1-sm(x,470,735))
for k in range(N): shadow(warp(a,x,y-88*k/(N-1)*f),440,822,380,26).save(f'{OUT}/plank_{k:02d}.webp',quality=88)
a=noshadow(load(C+'12_pushup_scap.png'),700)[:860]; a=np.pad(a,((40,0),(0,0),(0,0))); x,y=grid(a)
f=(1-sm(abs(x-460),130,265))*(1-sm(y,640,760))
for k in range(N): shadow(warp(a,x,y-(-28+88*k/(N-1))*f),460,838,390,26).save(f'{OUT}/scap_{k:02d}.webp',quality=88)
a=load(sys.argv[1]); H,W=a.shape[:2]; x,y=grid(a); px,py=435,556
def knees(q):
    th=np.radians(30*q)*sm(y,py-70,py+60); c,s=np.cos(th),np.sin(th); dx,dy=x-px,y-py
    u=c*dx-s*dy; v=s*dx+c*dy           # genoux vers la droite de l'image
    k1,k2,k3=1-.42*q,1-.62*q,1-.12*q; L1,L2=215,95   # short, cuisses, tibias raccourcis (genoux vers l'avant)
    e1=L1*k1; e2=e1+L2*k2
    vv=np.where(v<0,v,np.where(v<e1,v/k1,np.where(v<e2,L1+(v-e1)/k2,L1+L2+(v-e2)/k3)))
    return warp(a,px+u,py+vv)
for k in range(N): knees(k/(N-1)).save(f'{OUT}/knees_{k:02d}.webp',quality=88)
