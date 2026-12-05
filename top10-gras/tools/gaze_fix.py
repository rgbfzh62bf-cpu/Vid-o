# bords de plans où le regard n'est pas caméra (raw/edges.json, 30 i/s) :
#  son faible sur la zone -> on coupe son+image ; sinon image seule remplacée (plan voisin propre) -> plan.json + vplan.json
import json, wave, numpy as np
B='/home/user/Vid-o/top10-gras/'; R=B+'raw/'
P=json.load(open(B+'plan.json')); E=json.load(open(R+'edges.json'))
w=wave.open(R+'a.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
db=20*np.log10(np.sqrt(np.convolve(a**2,np.ones(160)/160,'same')[::160])+1e-9); th=np.percentile(db,10)+8
def lvl(t0,t1): return float(db[int(t0*100):max(int(t1*100),int(t0*100)+1)].max()-th)
def off(r): return r[1]<0 or r[1]>0.25 or r[3]>0.5 or r[4]<-13 or r[4]>15 or r[5]>0.45   # side>0,5 : tête un peu tournée + yeux caméra = OK (vérifié à l'œil)
def sus(fr):   # regard ailleurs soutenu : ≥3 images de suite (0,1 s) ; un clignement isolé passe
    o=[off(r) for r in fr]; m=[False]*len(o); i=0
    while i<len(o):
        if o[i]:
            j=i
            while j<len(o) and o[j]: j+=1
            if j-i>=3: m[i:j]=[True]*(j-i)
            i=j
        else: i+=1
    return m
def clean_at(t):   # regard caméra à t (fenêtres mesurées seulement)
    for e in E.values():
        for k in ('in','out'):
            x=e[k]
            if x and x[0][0]<=t<=x[-1][0]: return not off(min(x,key=lambda r:abs(r[0]-t)))
    return None
def clean(t0,t1): return all(clean_at(t) for t in np.arange(t0,t1+1e-6,1/30))
log=[]
import re
gid=lambda p:re.match(r'p\d+[a-z]?',p['id']).group(0)
for k,p in enumerate(P):
    p['vin'],p['vout']=p['src_in'],p['src_out']
    first=k==0 or gid(P[k-1])!=gid(p); last=k==len(P)-1 or gid(P[k+1])!=gid(p)   # bords de phrase seulement
    fr=[r for r in E[p['id']]['in'] if r[0]>=p['src_in']-1e-3 and r[0]<=p['src_out']] if first else []
    ys=[r[4] for r in E[p['id']]['in'] if r[0]>=p['src_in']+0.35 and r[1]>=0] or [r[4] for r in fr if r[1]>=0]
    yset=float(np.median(ys)) if ys else 0   # tête stabilisée (face caméra) ; avant : encore en train de tourner
    def settle(so):
        idx=[i for i,x in enumerate(so) if x and fr[i][0]<=p['src_in']+0.6]
        if not fr or not idx: return p['src_in']
        return fr[idx[-1]+1][0] if idx[-1]+1<len(fr) else p['src_out']
    se=settle(sus(fr)); sy=settle([a or abs(r[4]-yset)>5 for a,r in zip(sus(fr),fr)])
    if sy>p['src_in']+0.02 and lvl(p['src_in'],sy)<12: log.append((p['id'],'début coupé',round(sy-p['src_in'],2))); p['src_in']=p['vin']=sy
    elif se>p['src_in']+0.02:   # yeux ailleurs pendant la parole : image seule remplacée
        if lvl(p['src_in'],se)<12: log.append((p['id'],'début coupé',round(se-p['src_in'],2))); p['src_in']=p['vin']=se
        else: p['vin']=se; log.append((p['id'],'début image',round(se-p['src_in'],2)))
    fr=[r for r in E[p['id']]['out'] if r[0]<=p['src_out']+1e-3 and r[0]>=max(p['src_in'],p['src_out']-0.8)] if last else []
    ys=[r[4] for r in fr if r[0]<=p['src_out']-0.35 and r[1]>=0]; yset=float(np.median(ys)) if ys else 0
    so=[a or (abs(r[4]-yset)>5 and r[0]>p['src_out']-0.6) for a,r in zip(sus(fr),fr)]; en=next((r[0] for r,x in zip(fr,so) if x),None)
    if en is not None and en<p['src_out']-0.02:
        if lvl(en,p['src_out'])<6: log.append((p['id'],'fin coupée',round(p['src_out']-en,2))); p['src_out']=p['vout']=max(en,p['src_in'])
        else: p['vout']=max(en,p['vin']); log.append((p['id'],'fin image',round(p['src_out']-en,2)))
P=[p for p in P if (p['src_out']-p['src_in']>=0.08 and lvl(p['src_in'],p['src_out'])>=15) or log.append((p['id'],'supprimé (court ou sans voix)',round(lvl(p['src_in'],p['src_out']),1)))]   # zéro blanc
# zéro blanc : silence de tête > 0,06 s et de queue > 0,12 s rognés (seuil bruit+8 dB : garde s/f)
for p in P:
    x=db[int(p['src_in']*100):int(p['src_out']*100)]
    hs=next((i for i,v in enumerate(x) if v>=th+4),len(x))/100; ts=next((i for i,v in enumerate(x[::-1]) if v>=th+4),len(x))/100
    if hs>0.06:
        d=hs-0.06; p['src_in']=round(p['src_in']+d,3); p['vin']=max(p['vin'],p['src_in']); log.append((p['id'],'silence tête',round(d,2)))
    if ts>0.12:
        d=ts-0.12; p['src_out']=round(p['src_out']-d,3); p['vout']=min(p['vout'],p['src_out']); log.append((p['id'],'silence queue',round(d,2)))
# image manquante : prise sur le voisin (pré/post-roll regard caméra), sinon décalage dans le plan
for i,p in enumerate(P):
    ds=p['vin']-p['src_in']; de=p['src_out']-p['vout']
    if ds>0:
        if i>0 and P[i-1]['vout']==P[i-1]['src_out'] and clean(P[i-1]['vout'],P[i-1]['vout']+ds): P[i-1]['vout']+=ds; log.append((p['id'],'début <- fin plan précédent',round(ds,2)))
        elif clean(p['vout'],p['vout']+ds): p['vout']+=ds; log.append((p['id'],'début : image décalée',round(ds,2)))
        else: log.append((p['id'],'NON RÉSOLU début',round(ds,2)))
    if de>0:
        if i+1<len(P) and P[i+1]['vin']==P[i+1]['src_in'] and clean(P[i+1]['vin']-de,P[i+1]['vin']): P[i+1]['vin']-=de; log.append((p['id'],'fin <- début plan suivant',round(de,2)))
        elif clean(p['vin']-de,p['vin']): p['vin']-=de; log.append((p['id'],'fin : image décalée',round(de,2)))
        else: log.append((p['id'],'NON RÉSOLU fin',round(de,2)))
T=0
for p in P: p['start']=round(T,3); T+=p['src_out']-p['src_in']; p['end']=round(T,3)
json.dump(P,open(B+'plan.json','w'),indent=1)
json.dump([{'vin':round(p['vin'],3),'vout':round(p['vout'],3),'ds':0,'de':0} for p in P],open(B+'vplan.json','w'),indent=1)
for l in log: print(*l)
print('plans',len(P),'durée',round(T,2))
