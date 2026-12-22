# Rush -> plan.json : 1 plan par phrase (bonne prise), pauses internes coupées, amorce 0.04 s / queue 0.15 s (comme la réf), fin +0.5 s
import json, wave, numpy as np
B='/home/user/Vid-o/kill-make-nutrition/'; R=B+'raw/'; SRC='IMG_1911.MOV'
w=wave.open(R+'a16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=160; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9)
lo=np.percentile(db,10)+8
# (id, [îles de parole], temps source du mot-clé où la ligne apparaît)
S=[('g1', [(4.75, 7.58)], 6.56),
   ('d1', [(18.24, 20.71)], 20.04),
   ('g2', [(33.07, 34.99)], 33.62),
   ('d2', [(38.64, 40.45)], 39.04),
   ('g3', [(44.95, 46.72)], 45.76),
   ('d3', [(49.28, 50.9)], 50.14),
   ('g4', [(58.36, 60.43)], 58.88),
   ('d4', [(64.11, 65.97)], 64.76),
   ('g5', [(70.12, 70.8), (71.69, 73.29)], 72.45),
   ('d5', [(77.53, 79.0)], 77.94),
   ('g6', [(91.27, 93.05)], 92.56),
   ('d6', [(96.16, 97.97)], 96.96),
   ('g7', [(105.47, 108.43)], 107.38),
   ('d7', [(112.07, 114.27)], 112.54),
   ('e0', [(115.66, 116.65)], None),
   ('e1', [(117.49, 118.19)], None)]
LEAD,TAIL,HOLD,KEEP=0.04,0.15,0.50,0.06
def ext(s0,s1):
    i=int(s0*100); j=i
    while j>i-35 and db[j-1]>lo: j-=1
    k=int(s1*100); m=k
    while m<k+35 and db[m]>lo: m+=1
    return j/100,m/100
plan=[];T=0
for n,(sid,isl,kw) in enumerate(S):
    parts=[ext(*p) for p in isl]; last=n==len(S)-1
    for q,(st,en) in enumerate(parts):
        a0=st-(LEAD if q==0 else KEEP/2); a1=en+((HOLD if last else TAIL) if q==len(parts)-1 else KEEP/2)
        N=round((a1-a0)*30); a1=a0+N/30
        show=None
        if q==0 and kw is None: show=None
        seg={'id':f'{sid}_{q}','sent':sid,'src':SRC,'src_in':round(a0,3),'src_out':round(a1,3),'start':round(T,3)}
        if kw is not None and a0<=kw<a1: seg['show']=round(T+kw-a0,3)
        T+=N/30; seg['end']=round(T,3); plan.append(seg)
json.dump(plan,open(B+'plan.json','w'),indent=1)
for p in plan: print(p['id'],p['src_in'],p['src_out'],p['start'],p.get('show'))
print('total',round(T,3))
