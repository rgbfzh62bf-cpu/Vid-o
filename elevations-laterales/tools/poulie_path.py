# chemin fluide réf→frame clip poulie (Viterbi : continuité + bouclage repos 52→0)
import cv2,numpy as np,json,sys
S=sys.argv[1]
def feat(f):
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)[:735,230:760]
    g=cv2.resize(g,(66,92)).astype(np.float32); return (g-g.mean())/(g.std()+1e-6)
cap=cv2.VideoCapture(S+'/drive_poulie.mp4'); D=[]
while True:
    r,f=cap.read()
    if not r: break
    D.append(feat(f))
D=np.array(D); K=len(D)
cap=cv2.VideoCapture(S+'/ref/ref.mp4'); fps=cap.get(5); T=[];E=[];n=0
while True:
    r,f=cap.read()
    if not r: break
    t=n/fps; n+=1
    if n%2: continue
    T.append(t); f=cv2.resize(f,(888,1920))[792:792+788]
    E.append(((D-feat(f))**2).mean((1,2)))
T=np.array(T);E=np.array(E)
E[(T>2.3)&(T<5.95)]=0; E[(T>2.3)&(T<5.95),:48]=5  # écorché : repos
# transitions : avance de -1..+3 frames/pas, ou bouclage fin→début
N=len(T); cost=E[0].copy(); bp=np.zeros((N,K),int)
for i in range(1,N):
    nc=np.full(K,1e9); arg=np.zeros(K,int)
    for k in range(K):
        for d,pen in ((-1,.4),(0,.05),(1,0),(2,.02),(3,.15)):
            j=k-d
            if 0<=j<K and cost[j]+pen<nc[k]: nc[k]=cost[j]+pen; arg[k]=j
        if k<=3:
            j=K-1-np.argmin(cost[::-1][:4]); 
            if cost[j]+.05<nc[k]: nc[k]=cost[j]+.05; arg[k]=j
    cost=nc+E[i]; bp[i]=arg
k=int(cost.argmin()); path=[k]
for i in range(N-1,0,-1): k=bp[i][k]; path.append(k)
path=path[::-1]
json.dump([[round(float(t),3),int(k)] for t,k in zip(T,path)],open('poulie_match.json','w'))
print(' '.join(f'{t:.2f}:{k}' for t,k in zip(T,path) if t>0.9 and int(t*25)%2==0))
