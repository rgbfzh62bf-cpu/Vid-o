import cv2,numpy as np,sys,json
k=sys.argv[1]; src=sys.argv[2] if len(sys.argv)>2 else f's2/v{k}.png'
f=cv2.imread(src).astype(np.float32); H,W=f.shape[:2]
B=json.load(open(f'boxes{k}.json'))
T=[];O=[]
for b,c in zip(B[:-1],B[1:]):
    g=(b[3]+c[1])//2; xs=slice(b[0]+12,b[2]-12)
    for dr in (4,5,6):
        T+= [f[g,xs],f[g,xs]]; O+=[f[b[3]-dr,xs],f[c[1]+dr,xs]]
T=np.concatenate(T);O=np.concatenate(O); A=[];Bb=[]
for ch in range(3):
    t,o=T[:,ch],O[:,ch]; a,bb=np.polyfit(t,o,1)
    for _ in range(4):
        r=np.abs(o-(a*t+bb)); m=r<np.percentile(r,50); a,bb=np.polyfit(t[m],o[m],1)
    A.append(a);Bb.append(bb)
A=np.array(A);Bb=np.array(Bb); print(k,'a',A.round(3),'b',Bb.round(1))
R=11; box=np.zeros((H,W),np.uint8); ring=np.zeros((H,W),np.uint8)
for x0,y0,x1,y1 in B:
    m=np.zeros((H,W),np.uint8)
    cv2.rectangle(m,(x0+R,y0),(x1-R,y1),255,-1); cv2.rectangle(m,(x0,y0+R),(x1,y1-R),255,-1)
    for cx,cy in [(x0+R,y0+R),(x1-R,y0+R),(x0+R,y1-R),(x1-R,y1-R)]: cv2.circle(m,(cx,cy),R,255,-1)
    box|=m
    ring|=cv2.dilate(m,np.ones((3,3)))-cv2.erode(m,np.ones((3,3)))
for b,c in zip(B[:-1],B[1:]):
    cv2.rectangle(ring,(b[0],b[3]-2),(max(b[2],c[2]),c[1]+2),255,-1)
out=f.copy(); bm=box>0
out[bm]=(f[bm]-Bb)/A
out=np.clip(out,0,255).astype(np.uint8)
cv2.imwrite(f's2/ring{k}.png',ring)
cv2.imwrite(f's2/ub{k}.png',out)
