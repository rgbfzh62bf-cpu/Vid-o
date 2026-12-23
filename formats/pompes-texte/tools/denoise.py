# image source nette et sans bruit : moyenne de 5 images 60 i/s recalees (aucun flou de mouvement)
from comp2 import *
from multiprocessing import Pool
import os
def one(k):
    cv2.setNumThreads(1);i=4+round(494*k/180);c=cv2.VideoCapture(D+'b60.mp4');c.set(1,max(i-2,0));V=[]
    for _ in range(5):
        ok,f=c.read()
        if ok:V.append(f.astype(np.float32))
    ref=cv2.imread(D+f'mt/f{k:03d}.png').astype(np.float32);z=min(range(len(V)),key=lambda j:np.abs(V[j]-ref).mean());err=np.abs(V[z]-ref).mean()
    g=lambda f:(255*(f.max(2)/255.)**.45).astype(np.uint8);G0=g(ref);S=ref.copy();W=np.ones((576,1080,1),np.float32);o=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    for j,f in enumerate(V):
        if j==z:continue
        u=o.calc(G0,g(f),None);w=cv2.remap(f,XX+u[...,0],YY+u[...,1],cv2.INTER_CUBIC)
        d=bl(np.abs(w-ref).max(2),1.2);q=np.exp(-(d/6.)**2)[...,None];S+=w*q;W+=q
    cv2.imwrite(D+f'mt/d{k:03d}.png',np.clip(S/W,0,255));return z,err
if __name__=='__main__':
    os.nice(5)
    with Pool(2) as p:r=p.map(one,range(180),chunksize=6)
    print('max ecart image',max(x[1] for x in r),'position',set(x[0] for x in r))
