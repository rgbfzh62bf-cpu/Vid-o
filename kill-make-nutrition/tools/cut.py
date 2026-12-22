# Rush -> plan.json : 1 plan par phrase (bonne prise), pauses internes coupées, amorce 0.04 s / queue 0.15 s (comme la réf), fin +0.5 s
import json, wave, numpy as np
B='/home/user/Vid-o/kill-make-nutrition/'; R=B+'raw/'; SRC='IMG_1912.MOV'
w=wave.open(R+'a16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=160; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9)
lo=np.percentile(db,10)+8
# (id, [îles de parole], temps source du mot-clé où la ligne apparaît)
S=[('g1', [(30.3, 32.99)], 31.96),
   ('d1', [(36.38, 38.67)], 37.98),
   ('g2', [(41.95, 43.86)], 43.21),
   ('d2', [(46.24, 48.19)], 47.54),
   ('g3', [(51.52, 53.43)], 52.16),
   ('d3', [(58.11, 59.56)], 58.97),
   ('g4', [(63.02, 65.42)], 63.54),
   ('d4', [(71.11, 73.31)], 71.37),
   ('g5', [(76.93, 78.65)], 77.65),
   ('d5', [(81.65, 83.23)], 82.17),
   ('g6', [(96.23, 98.02)], 97.53),
   ('d6', [(101.73, 103.43)], 102.13),
   ('g7', [(107.26, 110.17)], 109.14),
   ('d7', [(112.92, 114.99)], 113.4),
   ('e0', [(118.41, 119.4)], None),
   ('e1', [(120.5, 121.19)], None)]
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
