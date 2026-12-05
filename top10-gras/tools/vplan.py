# plan.json (son) + raw/off.npy (regard hors caméra, 10 i/s) -> vplan.json : plages image décalées (L/J-cuts) sans regard ailleurs
import json, numpy as np
B='/home/user/Vid-o/top10-gras/'
off=np.load(B+'raw/off.npy'); P=json.load(open(B+'plan.json'))
def isoff(t): i=int(t*10); return bool(off[i]) if 0<=i<len(off) else False
def clean(a,b): return not any(isoff(t) for t in np.arange(a,b,0.05))
V=[{'vin':p['src_in'],'vout':p['src_out']} for p in P]
for i,p in enumerate(P):
    a,b=p['src_in'],p['src_out']
    W=0.8
    st=[t for t in np.arange(a,min(b,a+W),0.02) if isoff(t)]
    ds=(np.floor(st[-1]*10)+1)/10-a if st else 0
    en=[t for t in np.arange(max(a,b-W),b,0.02) if isoff(t)]
    de=b-np.floor(en[0]*10)/10 if en else 0
    ds=max(0,min(ds,b-a)); de=max(0,min(de,b-a-ds))
    V[i]['vin']+=ds; V[i]['vout']-=de; V[i]['ds']=ds; V[i]['de']=de
rest=[]
for i in range(len(P)):
    de=V[i]['de']
    if de>0:
        if i+1<len(P) and clean(V[i+1]['vin']-de,V[i+1]['vin']): V[i+1]['vin']-=de
        elif clean(V[i]['vout']-0.0, V[i]['vout']) and i>0 and clean(V[i-1]['vout'],V[i-1]['vout']+de): V[i-1]['vout']+=de
        else:
            w=next((t for t in np.arange(P[i]['src_out'],P[i]['src_out']+10,0.1) if clean(t,t+de)),None)
            if w is not None: V[i]['extra']=[round(w,3),round(w+de,3)]
            else: rest.append((P[i]['id'],'fin',round(de,2)))
    ds=V[i]['ds']
    if ds>0:
        if i>0 and clean(V[i-1]['vout'],V[i-1]['vout']+ds): V[i-1]['vout']+=ds
        elif i+1<len(P) and clean(V[i+1]['vin']-ds,V[i+1]['vin']): V[i+1]['vin']-=ds
        else:
            w=next((t for t in np.arange(P[i]['src_in']-ds,P[i]['src_in']-10,-0.1) if clean(t,t+ds)),None)
            if w is not None: V[i]['pre']=[round(w,3),round(w+ds,3)]
            else: rest.append((P[i]['id'],'debut',round(ds,2)))
tv_extra=sum(v[k][1]-v[k][0] for v in V for k in ('extra','pre') if k in v)
ta=sum(p['src_out']-p['src_in'] for p in P); tv=sum(v['vout']-v['vin'] for v in V)+tv_extra
for v in V: v['vin']=round(v['vin'],3); v['vout']=round(v['vout'],3)
json.dump(V,open(B+'vplan.json','w'),indent=1)
print('son',round(ta,3),'image',round(tv,3),'non résolus',rest)
