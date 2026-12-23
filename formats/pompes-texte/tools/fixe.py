# A.npy -> B.npy : main du fond verrouillee (posee au sol), dessous de cuisse stable, haut de jambe (jambe.py) integre
from comp3 import *
A=np.load(D+'A.npy').astype(np.float32);n=len(A)
T=np.array([np.flatnonzero((a[:,250:420]>0).mean(1)>.3).min() for a in A]);a0,a1,b0,b1=396,440,292,404
H=[]
for k in range(n):
    w=np.arange(max(0,k-24),min(n,k+25));w=w[np.argsort(T[w])[:7]];H.append(np.median(A[w,a0:a1,b0:b1],0))
H=np.array(H);y,x=np.mgrid[a0:a1,b0:b1];r=np.minimum(np.minimum(y-a0-6,a1-1-y),np.minimum(x-b0,b1-1-x))/2.
A[:,a0:a1,b0:b1]=np.maximum(A[:,a0:a1,b0:b1],np.minimum(H,r))
A=np.array([jambe(A[k],k) for k in range(n)])
x0,x1=440,858;L=[]
for a in A:
    h=a[:500,x0:x1]>0;L.append(500-np.argmax(h[::-1],0))
L=np.array(L,np.float32);G=lambda a,sx,st=0:cv2.GaussianBlur(a,(0,0),sigmaX=sx,sigmaY=st or 1e-3,borderType=cv2.BORDER_REPLICATE)
def gx(a,s):return np.array([cv2.GaussianBlur(q[None],(0,0),s,borderType=cv2.BORDER_REPLICATE)[0] for q in a])
def med(a,m):p=np.pad(a,((m,m),(0,0)),'edge');return np.median(np.stack([p[i:i+n] for i in range(2*m+1)]),0).astype(np.float32)
base=gx(L,34);res=med(L-base,2);res=.25*np.pad(res,((1,1),(0,0)),'edge')[:-2]+.5*res+.25*np.pad(res,((1,1),(0,0)),'edge')[2:]
b=med(base,1);b=np.where(np.abs(base-b)>2,b,base);Y=gx(b+res,5);print('ecart moyen',np.abs(Y-L).mean().round(2),'max par x',np.abs(Y-L).max(0)[::40].round(),'trembl.',np.abs(np.diff(L-base,2,0)).mean().round(2),'->',np.abs(np.diff(Y-b,2,0)).mean().round(2))
w=(ss(x0,x0+28,XX)*(1-ss(x1-25,x1-1,XX)));O=np.zeros_like(A)
for k in range(n):
    y=np.empty(1080,np.float32);y[x0:x1]=Y[k];y[:x0]=y[x0];y[x1:]=y[x1-1];l=y.copy();l[x0:x1]=np.minimum(l[x0:x1],L[k]);c=1/np.sqrt(1+np.gradient(y)**2)
    t=(y-YY-.5)*c;z=np.where(YY>l-9,t,A[k]);z=np.where((YY<=l-9)&(YY>l-30),np.maximum(z,np.minimum(t,8)),z);O[k]=A[k]*(1-w)+z*w
np.save(D+'B.npy',O.astype(np.float16))
