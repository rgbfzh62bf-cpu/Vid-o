# Rush -> plan.json : 1 plan par phrase (bonne prise), bornes énergie affinées, amorce 0.04 s / queue 0.15 s (comme la réf)
import json, wave, numpy as np, sys
B='/home/user/Vid-o/kill-make/'; R=B+'raw/'
w=wave.open(R+'b16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=160; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9)
p10=np.percentile(db,10); lo=p10+8
# (id, début île, fin île, mot-clé : temps source d'apparition du texte ou None)
S=[('g1',7.75,9.16,8.06),('d1',14.23,15.73,14.68),('g2',21.32,23.53,21.64),('d2',27.21,29.52,27.74),
   ('g3',37.60,40.26,38.01),('d3',51.80,54.77,52.19),('g4',60.92,63.01,61.77),('d4',66.38,67.58,66.84),
   ('g5',73.38,74.90,73.94),('d5',79.67,81.97,80.22),('g6',87.80,90.11,88.74),('d6',95.96,98.95,96.54),
   ('g7',106.78,108.32,107.02),('d7',112.42,114.22,113.06),('e0',116.94,117.96,None),('e1',120.96,121.70,None)]
LEAD,TAIL,HOLD=0.04,0.15,0.50
plan=[];T=0
for k,(sid,s0,s1,kw) in enumerate(S):
    i=int(s0*100)
    j=i
    while j>i-35 and db[j-1]>lo: j-=1
    st=j/100
    i=int(s1*100); j=i
    while j<i+35 and db[j]>lo: j+=1
    en=j/100
    a0=st-LEAD; a1=en+(TAIL if k<len(S)-1 else HOLD)
    show=None if kw is None else round(T+max(kw,st)-a0,3)
    plan.append({'id':sid,'src_in':round(a0,3),'src_out':round(a1,3),'start':round(T,3),'show':show})
    T+=a1-a0; plan[-1]['end']=round(T,3)
json.dump(plan,open(B+'plan.json','w'),indent=1)
for p in plan: print(p)
print('total',round(T,3))
