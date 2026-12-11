# réf → frame clip poulie par hauteur du bras de travail (montée = frames montée, descente = frames descente)
import json,numpy as np
r=[x for x in json.load(open('poulie_height_ref.json')) if x[1] is not None]; c=json.load(open('poulie_height_clip.json'))
rt=np.array([x[0] for x in r]); rv=np.array([x[1] for x in r])
g=np.exp(-np.arange(-3,4)**2/4.5); g/=g.sum(); rv=np.convolve(np.pad(rv,3,mode='edge'),g,'valid')
ck=np.array([i for i,(t,h) in enumerate(c) if h is not None],float); cv=np.array([h for t,h in c if h is not None])
cv=np.convolve(np.pad(cv,1,mode='edge'),np.ones(3)/3,'valid')
P=int(ck[np.argmax(cv)])
up=(ck<=P)&(ck>=14); dn=ck>=P
uk,uv=ck[up],np.maximum.accumulate(cv[up]); dk,dv=ck[dn],np.minimum.accumulate(cv[dn])
# calage hauteurs réf ↔ clip sur la section pilote (réf 6.0 s + k/24)
A=np.polyfit(np.interp(6.0+ck/24,rt,rv),cv,1)
T=np.arange(0.5,12.9,1/30); H=np.polyval(A,np.interp(T,rt,rv))
peaks=[i for i in range(1,len(T)-1) if H[i]>=H[i-1] and H[i]>H[i+1] and H[i]>-0.5]
pt=np.array([T[i] for i in peaks]); pt=np.append(pt,pt[0]+10.4) if pt[0]+10.4>pt[-1]+1 else pt; thr=np.polyval(A,-0.78); k0=float(np.interp(thr,uv,uk)); print('pics réf',pt.round(2))
kd=float(np.interp(-thr,-dv,dk)); out=[]; tdn=None
up_t=[T[i] for i in range(1,len(T)) if H[i]>=thr>H[i-1]]  # instants où le bras décolle
for t,h in zip(T,H):
    if 2.30<=t<=5.90: out.append([round(t,3),52]); tdn=None; continue
    j=np.argmin(np.abs(pt-t)); rising=t<pt[j]
    if h>=thr: k=np.interp(h,uv,uk) if rising else np.interp(-h,-dv,dk); tdn=None
    elif rising:  # repos avant montée : frames de pré-montée du clip, jouées naturellement
        nu=[u for u in up_t if u>=t]+[pt[j]]; k=max(14,k0-(nu[0]-t)*24)
    else:  # fin de descente : le clip continue jusqu'à l'arrêt (frame 52)
        tdn=t if tdn is None else tdn; k=min(52,kd+(t-tdn)*24)
    out.append([round(t,3),round(float(k),2)])
json.dump(out,open('poulie_match.json','w')); print(' '.join(f'{t:.1f}:{k}' for t,k in out[::9]))
