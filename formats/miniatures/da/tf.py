# tf.py dir k top0 top1 -> photo_t.png fg_t.png : échelle k, tête top0 -> top1, centre x
import sys,cv2,numpy as np
d=sys.argv[1]; k,t0,t1=map(float,sys.argv[2:5])
p=cv2.resize(cv2.imread(d+'/photo_c.png'),(1080,1920)); f=cv2.resize(cv2.imread(d+'/fg_c.png',-1),(1080,1920))
M=np.float32([[k,0,540*(1-k)],[0,k,t1-k*t0]])
P=cv2.warpAffine(p,M,(1080,1920),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
inside=cv2.warpAffine(np.ones((1920,1080),np.float32),M,(1080,1920))
P=np.where(inside[...,None]>0.5,P,cv2.GaussianBlur(P,(0,0),25))
F=cv2.warpAffine(f,M,(1080,1920),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
cv2.imwrite(d+'/photo_t.png',P); cv2.imwrite(d+'/fg_t.png',F)
