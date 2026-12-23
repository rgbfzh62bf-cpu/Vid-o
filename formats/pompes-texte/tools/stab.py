# python3 stab.py : L.npy (SAM2) -> A.npy, contour lisse et stable (moyenne des images voisines recalees par flux optique)
from comp2 import *
from multiprocessing import Pool
def G8(k):return (255*(cv2.imread(D+f'mt/f{k:03d}.png').max(2)/255.)**.45).astype(np.uint8)
N=180
def flow(a,b):
    o=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);return cv2.GaussianBlur(o.calc(a,b,None),(0,0),4)
def one(k):
    cv2.setNumThreads(1);L=np.load(D+'L.npy',mmap_mode='r');n=len(L);g=G8(k);x,y=XX,YY;S=[];W=[]
    for d in range(-3,4):
        j=k+d
        if not 0<=j<n:continue
        l=bl(np.clip(np.array(L[j],np.float32),-6,6),1.6)
        if d:
            h=G8(j);u=flow(g,h);mx,my=x+u[...,0],y+u[...,1];l=cv2.remap(l,mx,my,cv2.INTER_LINEAR)
            e=np.abs(cv2.remap(h,mx,my,cv2.INTER_LINEAR).astype(np.float32)-g);w=np.exp(-d*d/5.)*np.exp(-bl(e,3)/9.)
        else:w=np.ones_like(x)
        S.append(l);W.append(w)
    S,W=np.array(S),np.array(W);l=(S*W).sum(0)/W.sum(0);l=bl(l,1.0)
    # un seul morceau + mains ; trous bouches
    b=(l>0).astype(np.uint8);q,lb,st,_=cv2.connectedComponentsWithStats(b);keep=np.zeros_like(b)
    for i in range(1,q):
        if st[i,4]>350:keep[lb==i]=1
    q,lb,st,_=cv2.connectedComponentsWithStats(1-keep)
    for i in range(1,q):
        if st[i,4]<250:keep[lb==i]=1
    # distance signee -> bord antialiase regulier
    def sd(b):return cv2.distanceTransform(b,2,5)-cv2.distanceTransform(1-b,2,5)
    l=np.where(keep>0,np.maximum(l,.02),np.minimum(l,-.02));s=sd((cv2.resize(l,None,fx=2,fy=2,interpolation=cv2.INTER_LINEAR)>0).astype(np.uint8));s=s-.5*np.sign(s)
    return cv2.resize(bl(s,2.4),(1080,576),interpolation=cv2.INTER_AREA).astype(np.float32)/2
if __name__=='__main__':
    n=len(np.load(D+'L.npy',mmap_mode='r'))
    with Pool(4) as p:A=np.array(p.map(one,range(n)))
    np.save(D+'A.npy',A.astype(np.float16));print(A.shape)
