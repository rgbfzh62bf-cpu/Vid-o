from comp2 import *
import sys
R=[]
for k in [int(x) for x in sys.argv[2:]]:
    f=cv2.imread(D+f'mt/f{k:03d}.png');m=cv2.imread(D+f'mt/m{k:03d}.png',0).astype(np.float32)/255
    F,a=key(f,clean(desofa(f,m)));im=np.clip(lift(F)*1.3,0,255)*a[...,None]+np.array([60,170,60])*(1-a[...,None]);im=im[60:510].astype(np.uint8).copy();cv2.putText(im,str(k),(5,40),0,1.4,(255,255,255),3);R.append(cv2.resize(im,(640,267),interpolation=cv2.INTER_AREA))
while len(R)%4:R.append(R[-1]*0)
cv2.imwrite(D+sys.argv[1],np.vstack([np.hstack(R[i:i+4]) for i in range(0,len(R),4)]))
