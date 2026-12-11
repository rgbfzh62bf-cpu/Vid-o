# vrai instant de chaque image pilote (la réf 60 i/s contient des images répétées) → retimer le clip Wan sans saccade
# usage: content_times.py ref.mp4 dv_dir out.json   (dv = frames pilote a###, b### ; segments 1.2-2.9 et 5.25-11.6)
import cv2,json,sys,glob,numpy as np
ref,dv,out=sys.argv[1:4]
c=cv2.VideoCapture(ref);fps=c.get(5);R=[];k=0
while 1:
    ok,f=c.read()
    if not ok:break
    t=k/fps;k+=1
    if 1.0<t<3.0 or 5.0<t<11.8: R.append((t,cv2.resize(f[792:1580],(222,197)).astype(np.float32)))
# runs d'images identiques dans la réf → instant de contenu = début du run
ct=[];prev=None;start=None
for t,f in R:
    if prev is None or np.abs(f-prev).mean()>0.8: start=t
    ct.append(start);prev=f
RT=np.array([t for t,_ in R]);RF=[f for _,f in R]
res=[]
for p in sorted(glob.glob(dv+'/*.png')):
    nm=p.split('/')[-1]; seg=nm[0]; i=int(nm[1:4])-1
    t0=(1.2 if seg=='a' else 5.25)+i/24
    g=cv2.resize(cv2.imread(p),(222,197)).astype(np.float32)
    cand=[j for j in range(len(RT)) if abs(RT[j]-t0)<0.06]
    j=min(cand,key=lambda j:np.abs(RF[j]-g).mean())
    res.append([nm,t0,ct[j]])
json.dump(res,open(out,'w'))
d=np.array([r[2] for r in res]);print('dups',int((np.diff(d)<1e-6).sum()),'of',len(d))
