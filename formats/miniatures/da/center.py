# center.py <dir> : recentre la tête (alpha) au milieu -> photo_c.png + fg_c.png (992x1832)
import cv2,sys,numpy as np
d=sys.argv[1]; p=cv2.imread(d+'/photo.png'); H,W=p.shape[:2]
a=cv2.resize(cv2.imread(d+'/alpha.png',0),(W,H),interpolation=cv2.INTER_AREA)
rows=np.where(a.max(1)>128)[0]; top=rows[0]; band=a[top:top+int(H*.18)].astype(np.float32)
hx=(band.sum(0)*np.arange(W)).sum()/band.sum(); dx=int(round(W/2-hx)); print(d,'dx',dx)
M=np.float32([[1,0,dx],[0,1,0]])
pc=cv2.warpAffine(p,M,(W,H),borderMode=cv2.BORDER_REPLICATE); ac=cv2.warpAffine(a,M,(W,H),borderMode=cv2.BORDER_CONSTANT,borderValue=0)
st=np.zeros((H,W),np.float32)
if dx>0: st[:,:dx+20]=1
elif dx<0: st[:,W+dx-20:]=1
st=cv2.GaussianBlur(st,(0,0),15)[...,None]; bl=cv2.GaussianBlur(pc,(0,0),25)
pc=(pc*(1-st)+bl*st).astype(np.uint8)
cv2.imwrite(d+'/photo_c.png',pc); cv2.imwrite(d+'/fg_c.png',np.dstack([pc,ac]))
