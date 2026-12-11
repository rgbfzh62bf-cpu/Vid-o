# remplace les images en double d'un clip 24 i/s par une image intermédiaire (flux optique) → mouvement régulier
import cv2,numpy as np,sys
src,out=sys.argv[1],sys.argv[2]; c=cv2.VideoCapture(src); F=[]
while 1:
    ok,f=c.read()
    if not ok: break
    F.append(f)
sm=lambda a: cv2.resize(a,(270,240)).astype(float)
d=[np.abs(sm(F[i+1])-sm(F[i])).mean() for i in range(len(F)-1)]
g=lambda a: cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); h,w=F[0].shape[:2]
gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
def mid(a,b):  # image à mi-chemin a→b
    fab=cv2.calcOpticalFlowFarneback(g(a),g(b),None,0.5,4,25,4,7,1.5,0); fba=cv2.calcOpticalFlowFarneback(g(b),g(a),None,0.5,4,25,4,7,1.5,0)
    wa=cv2.remap(a,gx-fab[...,0]*0.5,gy-fab[...,1]*0.5,cv2.INTER_LINEAR); wb=cv2.remap(b,gx-fba[...,0]*0.5,gy-fba[...,1]*0.5,cv2.INTER_LINEAR)
    return cv2.addWeighted(wa,0.5,wb,0.5,0)
fix=[i+1 for i in range(1,len(d)-1) if d[i]<0.35*min(d[i-1],d[i+1]) and min(d[i-1],d[i+1])>1.5]
print('doublons',fix)
for i in fix:
    if i+1<len(F): F[i]=mid(F[i-1],F[i+1])
vw=cv2.VideoWriter(out,cv2.VideoWriter_fourcc(*'mp4v'),24,(w,h))
for f in F: vw.write(f)
vw.release()
