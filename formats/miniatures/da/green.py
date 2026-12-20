import cv2,numpy as np,sys
from PIL import Image
src,dst=sys.argv[1],sys.argv[2]
im=np.array(Image.open(src).convert('RGBA'));rgb=im[:,:,:3].astype(np.float32);al=im[:,:,3]
r,g,b=[rgb[:,:,i] for i in range(3)]
m=((g>r+18)&(g>b+12)&(g>35)&(al>100)).astype(np.uint8)
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31)))
n,lab,st,_=cv2.connectedComponentsWithStats(m);k=1+np.argmax(st[1:,4]);m=(lab==k).astype(np.uint8)
cnt,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
hull=cv2.convexHull(max(cnt,key=cv2.contourArea));mm=np.zeros_like(m);cv2.fillPoly(mm,[hull],1)
mm=(mm&(al>100)).astype(np.float32);mf=cv2.GaussianBlur(mm,(0,0),2.5)[...,None]
ys,xs=np.where(mm>0);y0,y1=ys.min(),ys.max();yy=np.mgrid[:mm.shape[0],:mm.shape[1]][0]
t=np.clip((yy-y0)/(y1-y0),0,1)[...,None]
green=np.array([95,240,135],np.float32)*(1-t)+np.array([20,160,65],np.float32)*t
edge=np.clip((mf[...,0]-cv2.GaussianBlur(mm,(0,0),6))*3,0,1)[...,None]
out=rgb*(1-mf)+green*(1-edge*.35)*mf
Image.fromarray(np.dstack([out.clip(0,255),al]).astype(np.uint8)).save(dst)
print(int(xs.mean()),int(ys.mean()))
