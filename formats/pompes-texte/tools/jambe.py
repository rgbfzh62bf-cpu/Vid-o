# bord haut de la jambe du fond : tissu (bleu nuit/noir) contre canape (vert), courbe optimale par image puis lissee dans le temps
from comp3 import *
from multiprocessing import Pool
XA,XB=520,925
gc=lambda a:(a[...,1]-.5*a[...,0]-.5*a[...,2])/(a.sum(2)+12)
def edge(k):
    cv2.setNumThreads(1);A=np.load(D+'A.npy',mmap_mode='r');s=np.array(A[k],np.float32);f=cv2.imread(D+f'mt/d{k:03d}.png').astype(np.float32)
    F=np.dstack([cv2.GaussianBlur(f[...,c],(0,0),sigmaX=5,sigmaY=1.3) for c in range(3)]);B=np.dstack([cv2.GaussianBlur(P[...,c],(0,0),sigmaX=5,sigmaY=1.3) for c in range(3)])
    q=gc(F)[:,XA:XB];b=gc(B)[:,XA:XB];th=np.maximum(b*.5,.006);e=np.clip((q-th)/.012,-1,1)      # + canape, - tissu
    d=np.log((F.sum(2)+12)/(B.sum(2)+12))[:,XA:XB];e=np.where(d<-.35,np.minimum(e,-.6),e)
    h=s[:,XA:XB]>0;ys=np.argmax(h,0).astype(np.float32);n=XB-XA
    C=np.cumsum(-e,0);T=C[-1]*0;m=np.full(e.shape,1e3,np.float32)
    for x in range(n):
        y0=int(ys[x]);a=max(y0-45,5);z=min(y0+10,570)
        c=np.cumsum(-e[a:z,x]);c=c-c[-1]*0            # cout : tissu au-dessus du bord
        up=np.concatenate([[0],c[:-1]]);dn=np.cumsum(e[a:z,x][::-1])[::-1];m[a:z,x]=up+np.minimum(np.pad(dn,(0,12))[:len(dn)],1e9)
    # programmation dynamique, pente limitee
    J=m[:,0].copy();bk=np.zeros(e.shape,np.int16);Yi=np.arange(e.shape[0])
    for x in range(1,n):
        O=np.stack([np.roll(J,r)+.25*abs(r) for r in(-2,-1,0,1,2)]);i=O.argmin(0);bk[:,x]=Yi-np.array([-2,-1,0,1,2])[i];J=O.min(0)+m[:,x]
    y=int(J.argmin());Y=np.zeros(n,np.float32)
    for x in range(n-1,-1,-1):Y[x]=y;y=int(bk[y,x]) if x else y
    return Y,ys
if __name__=='__main__':
    n=len(np.load(D+'A.npy',mmap_mode='r'))
    with Pool(3) as p:r=p.map(edge,range(n))
    Y=np.array([a for a,_ in r]);S=np.array([b for _,b in r]);np.savez(D+'jb.npz',raw=Y,sam=S)
    M=np.median(np.stack([np.pad(Y,((1,1),(0,0)),'edge')[i:i+n] for i in range(3)]),0).astype(np.float32);M=cv2.GaussianBlur(M,(0,0),sigmaX=6,sigmaY=.7,borderType=cv2.BORDER_REPLICATE);np.savez(D+'jb.npz',raw=Y,sam=S,y=M)
    print(n,'ecart jambe/SAM',np.abs(M-S).mean(1).round(1)[:40].tolist())
