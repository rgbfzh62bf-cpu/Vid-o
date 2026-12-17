# Compose 1 pose détourée sur un fond (même rendu que compose.py : harmonize) -> photo 992x1832 pour miniature.js
# python3 poses/compose_one.py <pose.png> <fond.jpg> <sortie.png> <echelle> <ox> <oy>
import sys, cv2, numpy as np
src=open('/home/user/Vid-o/formats/miniatures/poses/compose.py').read()
exec(src[src.index('def harmonize'):src.index('for k,(bg,theme)')])
pose,bgf,out,s,ox,oy=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6])
Wc,Hc=992,1832
cut=cv2.imread(pose,cv2.IMREAD_UNCHANGED); img=cv2.resize(cut,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
rgb=img[...,:3].astype(np.float32); img[...,:3]=np.clip(rgb+0.6*(rgb-cv2.GaussianBlur(rgb,(0,0),1.3)),0,255).astype(np.uint8)
b=cv2.imread(bgf); sc=max(Wc/b.shape[1],Hc/b.shape[0]); b=cv2.resize(b,None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC)
yb=(b.shape[0]-Hc)//2; xb=(b.shape[1]-Wc)//2; b=b[yb:yb+Hc,xb:xb+Wc]
back=cv2.GaussianBlur(b,(0,0),7).astype(np.float32)*0.82
lay=np.zeros((Hc,Wc,4),np.float32)
xa,ya=max(0,ox),max(0,oy); xb_,yb_=min(Wc,ox+img.shape[1]),min(Hc,oy+img.shape[0])
lay[ya:yb_,xa:xb_]=img[ya-oy:yb_-oy,xa-ox:xb_-ox]
o=harmonize(lay[...,:3],lay[...,3:]/255,back)
cv2.imwrite(out,np.clip(o,0,255).astype(np.uint8))
